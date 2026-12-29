"""pack.py [<lang>...]: <lang>/interface.txt + <lang>/game.txt -> dist/<lang>.eqlang, the one file a player downloads
for a language, and dist/languages.txt, a line for each .eqlang there (no <lang>: all of them): code, file, size, SHA-256, format version, the language's own name (parted by spaces, the name last).

The file, little-endian (read by the client's crates/lang/src/file.rs):
  8  "EQOALANG"
  2  format version (FORMAT)
  1  the code's length, and the code
  4  w entries    4  u entries    4  g entries    4  the text's length    8  check
  w's rows, 2 bytes each, rising; w's keys, 6 each; g's keys, 6 each, in the order of their text
  LZMA: its properties' byte, its dictionary's size (4), its stream
The text unpacked: each w entry's, each u entry's English and its translation, each g entry's; every one ended by a NUL.
A key is 48 bits: FNV-1a-64 of the English, its top 16 bits xored on its low 48. The check is FNV-1a-64 of all from the
code to the keys but itself, then of the text. Hashes do not compress, so they are kept out of the LZMA; the g entries go by
their text (sorted), which puts like beside like and saves far more than sorted hashes would.

The s entries (the server's lines with {} holes) are all in one g entry, the English of which is SERVER, no line's: each its English,
U+0001, its translation, U+0002, sorted by the English. A client from before them has one g entry more that it never asks for.

Two English lines of one pack with one key would show the wrong text, so the tool stops at one. A line that is in no pack
is shown as one that is with odds of (g entries) in 2^48, printed for each pack."""
import hashlib,lzma,os,re,struct,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
FORMAT=1; MAGIC=b'EQOALANG'; OUT='dist'; SERVER='\x01server'; M48=2**48-1
def fnv(b,h=0xcbf29ce484222325):
    for x in b: h=((h^x)*0x100000001b3)&(2**64-1)
    return h
key=lambda h:(h>>48)^(h&M48)
six=lambda k:k.to_bytes(6,'little')
un=lambda s:re.sub(r'\\(.)',lambda m:{'n':'\n','t':'\t'}.get(m[1],m[1]),s,flags=re.S)
NAMES={"es":"Español","pt-BR":"Português (Brasil)","fr":"Français","de":"Deutsch","ru":"Русский","ja":"日本語","ko":"한국어",
       "zh-CN":"简体中文","pl":"Polski","tr":"Türkçe"} # as the client's own list has them, in its order
def entries(l):
    w,u,g,sv={},{},{},{}
    for f in(f'{l}/interface.txt',f'{l}/game.txt'):
        if not os.path.exists(f): print(f'{l}: no {f}'); continue
        for n,line in enumerate(open(f,encoding='utf-8',newline='\n').read().split('\n'),1):
            p=line.split('\t')
            if not line or line[0]=='#': continue
            if p[0]=='w' and len(p)==4: w[int(p[1])]=(int(p[2],16),un(p[3]))
            elif p[0]=='u' and len(p)==3: u.setdefault(un(p[1]),un(p[2])) # the interface's before the game's
            elif p[0]=='s' and len(p)==3: sv[un(p[1])]=un(p[2])
            elif p[0]=='g' and len(p)==3: g[int(p[1],16)]=un(p[2])
            else: sys.exit(f'{f}:{n}: not an entry: {line[:80]!r}')
    bad=[e for e in sv if any(c in e+sv[e] for c in'\x01\x02')]
    if bad: sys.exit(f'{l}: U+0001 or U+0002 in {bad[0]!r}')
    if sv: g[fnv(SERVER.encode())]=''.join(f'{e}\x01{sv[e]}\x02' for e in sorted(sv))
    return w,u,g
def squeeze(b):
    best=None
    for lc,pb in((3,0),(4,0),(2,0),(0,0),(3,2),(0,2)):
        f=[dict(id=lzma.FILTER_LZMA1,preset=9|lzma.PRESET_EXTREME,lc=lc,lp=0,pb=pb,dict_size=1<<23)]
        z=lzma.compress(b,format=lzma.FORMAT_RAW,filters=f)
        if best is None or len(z)<len(best[1]): best=(pb*45+lc,z)
    return best[0],1<<23,best[1]
def make(l,name):
    w,u,g=entries(l)
    if not w and not u: sys.exit(f'{l}: no entries')
    seen={}
    for h in g:
        if seen.setdefault(key(h),h)!=h: sys.exit(f'{l}: {h:016x} and {seen[key(h)]:016x} have one key: a longer key, or another line')
    W=sorted(w); U=sorted(u); G=sorted(g,key=lambda h:(g[h],h))
    texts=[w[r][1] for r in W]+[x for e in U for x in(e,u[e])]+[g[h] for h in G]
    bad=[x for x in texts if '\0' in x]
    if bad: sys.exit(f'{l}: a NUL in {bad[0]!r}')
    if W and not(0<=W[0] and W[-1]<65536): sys.exit(f'{l}: a row past 65535')
    text=''.join(x+'\0' for x in texts).encode()
    code=bytes([len(l)])+l.encode()
    counts=struct.pack('<4I',len(W),len(U),len(G),len(text))
    keys=struct.pack(f'<{len(W)}H',*W)+b''.join(six(key(w[r][0])) for r in W)+b''.join(six(key(h)) for h in G)
    props,size,z=squeeze(text)
    b=MAGIC+struct.pack('<H',FORMAT)+code+counts+struct.pack('<Q',fnv(text,fnv(keys,fnv(code+counts))))+keys+struct.pack('<BI',props,size)+z
    # read back as the client reads it
    f=[dict(id=lzma.FILTER_LZMA1,dict_size=size,lc=props%9,lp=props//9%5,pb=props//45)]
    assert lzma.LZMADecompressor(format=lzma.FORMAT_RAW,filters=f).decompress(z,len(text))==text
    os.makedirs(OUT,exist_ok=True); p=f'{OUT}/{l}.eqlang'; open(p+'.new','wb').write(b); os.replace(p+'.new',p)
    print(f'{l} ({name}): w {len(W)}, u {len(U)}, g {len(G)}; text {len(text)}, keys {len(keys)}, LZMA {len(z)} (lc {props%9} pb {props//45}); file {len(b)} bytes; '
          f'no key twice; an unknown line taken for a known one: {len(G)/2**48:.1e}')
def index(own):
    """every pack there, read from its own head"""
    out=[]
    for l,name in own.items():
        p=f'{OUT}/{l}.eqlang'
        if not os.path.exists(p): continue
        b=open(p,'rb').read(); v=struct.unpack_from('<H',b,8)[0]
        assert b[:8]==MAGIC and b[11:11+b[10]].decode()==l,p
        out.append(f'{l} {l}.eqlang {len(b)} {hashlib.sha256(b).hexdigest()} {v} {name}\n')
    open(f'{OUT}/languages.txt.new','w',encoding='utf-8',newline='\n').write('# code file size sha256 format name (tools/pack_bin.py)\n'+''.join(out))
    os.replace(f'{OUT}/languages.txt.new',f'{OUT}/languages.txt'); print(f'{OUT}/languages.txt: {len(out)} languages')
if __name__=='__main__':
    own=NAMES
    for l in sys.argv[1:] or own:
        if l not in own: sys.exit(f'{l}: not one of the client\'s languages ({", ".join(own)})')
        make(l,own[l])
    index(own)
