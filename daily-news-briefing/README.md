# Daily News Briefing

A short magazine style news page, one edition a day at 9 AM New York time: cover and nine sections, in the Anthropic brand kit look. LinkedIn topics go in the chat, not on the page. Every article is a header, a sub-header, one or two sentences and one link.

| Item | What it is |
|---|---|
| `SKILL.md` | The skill that makes an edition the same way each time |
| `routine-prompt.md` | Instructions for the unattended morning run |
| `template/index.html` | The page. It reads `data/YYYY-MM.json` beside it. Colors and type sit in one THEME block at the top, so a restyle starts there |
| `editions/` | Saved editions, one file a day |
| `references/edition-shape.md` | The parts of an edition |
| `scripts/check_edition.py` | Checks an edition before it goes on the page |

The morning run adds each edition to the live page. It does not commit here, so this folder holds the first three editions until someone adds more.

To see the page on your own computer, put the template in a folder with a `data` folder beside it, then run `python3 -m http.server` there.
