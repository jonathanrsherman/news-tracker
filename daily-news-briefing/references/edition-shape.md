# Shape of one edition

Every article is a header, a sub-header, one or two sentences and one link to the full article. Nothing else.

Each month has one data file on the page, `data/YYYY-MM.json`. It starts like this, newest edition first, and always ends with the closing entry `{"date": "end"}`:

```
{"month": "2027-01",
"editions": [
{ ...newest edition... },
{ ...older edition... },
{"date": "end"}
]}
```

One edition:

```json
{
 "date": "2026-12-25",
 "number": 2,
 "checked": "the morning of December 25, 2026",
 "quiet": "optional line, such as: Quiet today: Music Industry.",
 "cover": {
  "section": "world",
  "headline": "4 to 7 words",
  "deck": "one sentence, 25 words at most",
  "lines": [{"section": "ai", "text": "5 to 9 words"}]
 },
 "sections": [
  {
   "key": "world",
   "articles": [
    {
     "headline": "8 words at most",
     "sub": "12 words at most",
     "text": "1 or 2 sentences, 35 words at most",
     "source": {"name": "Outlet", "url": "https://..."}
    }
   ]
  }
 ],
 "linkedin": [{"topic": "a short title", "angle": "one sentence, 25 words at most", "source": "https://..."}]
}
```

- `key` is one of: world, politics, economy, ai, governance, marketing, media, music, sports. The page puts them in this order and gives each its name, color and drawing.
- `cover.section` picks the drawing on the cover. `cover.lines` holds 4 lines from other sections.
- `articles` holds 3 a section at most, apart from governance and sports.
- Governance is the section AI Governance and Enablement, added December 26, 2026. It holds up to nine, one a topic, in this order: AI Governance; AI Strategy; AI Product Management; Forward Deployed Engineer; AI Enablement and Adoption; Applied AI Engineer; AI Transformation; GenAI Content Creation; GenAI Music and Video Creation. Each also has `"topic": "AI Governance"`. Topics with no news are left out and named in the section's own `"quiet"` line, which sits beside `key` and `articles`.
- Sports holds seven, one a league, in this order: EPL, NBA, MLB, MLS, NHL, NFL, WTA. Each also has `"league": "EPL"`.
- Editions before December 26, 2026 have no governance section. They open as they were.
- The page still opens an edition saved in the first, longer shape (`lead`, `briefs`, `voices`, `leagues`) and cuts it down. The checker accepts only the short shape.
- Text is plain: no markup, no straight or curly double quotes, no em or en dashes. Apostrophes are fine.
- Addresses start with https:// and carry nothing after a ? or #.
