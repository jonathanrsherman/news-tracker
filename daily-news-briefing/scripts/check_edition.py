#!/usr/bin/env python3
"""Check one edition file, or a month file, before it goes on the page.
Usage: python3 check_edition.py edition.json
"""
import json
import re
import sys

KEYS = ["world", "politics", "economy", "ai", "governance", "marketing", "media", "music", "sports"]
LEAGUES = ["EPL", "NBA", "MLB", "MLS", "NHL", "NFL", "WTA"]
TOPICS = ["AI Governance", "AI Strategy", "AI Product Management", "Forward Deployed Engineer", "AI Enablement and Adoption",
          "Applied AI Engineer", "AI Transformation", "GenAI Content Creation", "GenAI Music and Video Creation"]
GOVERNANCE_FROM = "2026-12-26"
ARTICLE = {"headline", "sub", "text", "source"}
bad = []


def words(t):
    return len(str(t).split())


def sentences(t):
    """Count sentence ends: a stop, then a space and a capital, or the end. Skips a.m., p.m., initials and Jr."""
    t = re.sub(r"\b([ap])\.m\.", r"\1m", str(t))
    t = re.sub(r"\b(?:[A-Z]\.)+(?=\s)|\b(Jr|Sr|Mr|Ms|Dr|St|No|vs)\.(?=\s)", "X", t)
    return len(re.findall(r"[.!?](?=\s+[A-Z0-9$]|\s*$)", t)) or 1


def need(ok, msg):
    if not ok:
        bad.append(msg)


def url(u, where):
    need(re.fullmatch(r"https://[^\s?#\"'<>]+", u or ""), f"{where}: address must be https with no ? or #: {u}")


def text(o, where=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and (k == "url" or (k == "source" and "linkedin" in where)):
                url(v, f"{where}/{k}")
            else:
                text(v, f"{where}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            text(v, f"{where}[{i}]")
    elif isinstance(o, str):
        hit = re.search("[\"\u201c\u201d\u2018\u2013\u2014<>]", o)
        need(not hit, f"{where}: remove {hit.group(0) if hit else ''} from: {o[:60]}")


def article(a, where, label=None):
    where = f"{where}, {a.get('headline', 'no headline')}"
    for f in sorted(ARTICLE):
        need(a.get(f), f"{where}: {f} missing")
    extra = set(a) - ARTICLE - {label}
    need(not extra, f"{where}: remove {sorted(extra)}, an article has only a header, sub-header, description and link")
    need(words(a.get("headline", "")) <= 8, f"{where}: headline is 8 words at most")
    need(words(a.get("sub", "")) <= 12, f"{where}: sub is 12 words at most")
    need(words(a.get("text", "")) <= 35, f"{where}: text is 35 words at most")
    need(sentences(a.get("text", "")) <= 2, f"{where}: text is 2 sentences at most")
    s = a.get("source")
    need(isinstance(s, dict) and s.get("name") and s.get("url"), f"{where}: source needs one name and one url")


def edition(e):
    d = e.get("date", "?")
    need(re.fullmatch(r"\d{4}-\d\d-\d\d", d), f"{d}: date must be YYYY-MM-DD")
    need(isinstance(e.get("number"), int), f"{d}: number must be a whole number")
    c = e.get("cover", {})
    need(c.get("section") in KEYS, f"{d}: cover section unknown")
    need(1 <= words(c.get("headline", "")) <= 8, f"{d}: cover headline is 8 words at most")
    need(1 <= words(c.get("deck", "")) <= 25, f"{d}: cover deck is one sentence of 25 words at most")
    need(len(c.get("lines", [])) == 4, f"{d}: cover needs 4 lines")
    need(all(x.get("section") in KEYS for x in c.get("lines", [])), f"{d}: cover line section unknown")
    got = [s.get("key") for s in e.get("sections", [])]
    need(len(got) == len(set(got)) and set(got) <= set(KEYS), f"{d}: repeated or unknown section")
    need(got == [k for k in KEYS if k in got], f"{d}: sections are out of order")
    missing = [k for k in KEYS if k not in got and not (k == "governance" and d < GOVERNANCE_FROM)]
    need(not missing or e.get("quiet"), f"{d}: {missing} missing and not named in quiet")
    for s in e.get("sections", []):
        k, arts = s.get("key"), s.get("articles", [])
        need(set(s) - ({"quiet"} if k == "governance" else set()) == {"key", "articles"}, f"{d} {k}: a section has only key and articles, and governance may add quiet")
        if k == "sports":
            need([a.get("league") for a in arts] == LEAGUES, f"{d} sports: seven articles, one a league, in order")
        elif k == "governance":
            have, quiet = [a.get("topic") for a in arts], s.get("quiet", "")
            need(arts and have == [t for t in TOPICS if t in have], f"{d} governance: one article a topic, known names, in order")
            for t in TOPICS:
                need((t in have) != (t in quiet), f"{d} governance: {t} needs an article or a place in the quiet line, not both")
        else:
            need(1 <= len(arts) <= 3, f"{d} {k}: 3 articles at most, found {len(arts)}")
        for a in arts:
            article(a, f"{d} {k}", {"sports": "league", "governance": "topic"}.get(k))
    n = len(e.get("linkedin", []))
    need(3 <= n <= 4, f"{d}: 3 or 4 LinkedIn topics, found {n}")
    for t in e.get("linkedin", []):
        need(t.get("topic") and t.get("angle") and t.get("source"), f"{d}: a LinkedIn topic lacks a part")
        need(words(t.get("angle", "")) <= 25, f"{d}: angle is 25 words at most: {t.get('topic')}")
    text(e, d)


data = json.load(open(sys.argv[1], encoding="utf-8"))
eds = data["editions"] if "editions" in data else [data]
for e in eds:
    if e.get("date") != "end":
        edition(e)
print("\n".join(bad) if bad else "All good")
sys.exit(bool(bad))
