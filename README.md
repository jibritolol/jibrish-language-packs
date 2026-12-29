# Jibrish Language Packs

Translations of EverQuest Online Adventures for the [EQOA client](https://github.com/DabDavis/eqoa-rust-client-vanilla): menus, quests, items, creatures, signs and spell names.

| | Language | | Language |
| --- | --- | --- | --- |
| `es` | Español | `ja` | 日本語 |
| `pt-BR` | Português (Brasil) | `ko` | 한국어 |
| `fr` | Français | `zh-CN` | 简体中文 |
| `de` | Deutsch | `pl` | Polski |
| `ru` | Русский | `tr` | Türkçe |

Each pack is about 1.5 MB and optional. The files are in the [`languages` release](https://github.com/jibritolol/jibrish-language-packs/releases/tag/languages). In the game: Options > Extended > System > Language.

These are first versions, translated with AI. No native speaker has read them all, so expect mistakes. Spanish and Simplified Chinese also have the server's own messages (combat, merchants, errors); in the other languages those are still in English. So are spell descriptions in every language but Spanish.

## Fixing a translation

Open an issue with the wrong line and what it should say, or send a pull request:

- `<language>/interface.txt`: menus and the client's own words
- `<language>/game.txt`: quests, items, creatures and the rest
- `<language>/GLOSSARY*.md`: the names and terms every line keeps to

Each line has fields parted by tabs; change only the last one. `\n` is a new line, and `{}` is a name or number the game fills in, so keep every one.

`python pack.py de` then builds `dist/de.eqlang` and `dist/languages.txt`. It needs only Python 3.

## License

The translations, glossaries and `pack.py` are under the GNU Affero General Public License, version 3 or later ([LICENSE](LICENSE)), as far as they are ours to license. Much of the text is translated from the original game, which belongs to its owners. See [NOTICE](NOTICE).
