#!/usr/bin/env python3
"""Check the HTML of an email before it is sent.

  check.py email.html [--subject "..."] [--preheader "..."] [--provider klaviyo] [--personal] [--today 2027-01-15]

Prints what must be fixed, what to look at, and what this file cannot show. Leaves with 1 when something must be fixed.
Python 3.8 or newer, standard library only. Reads one local file, opens no links and sends nothing.
"""
import argparse
import datetime as dt
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VOID = {"img", "br", "hr", "meta", "link", "input", "area", "base", "col", "embed", "source", "track", "wbr"}
BLOCKED = {"button": "button elements", "script": "scripts", "form": "forms", "input": "form fields", "iframe": "embedded frames", "object": "embedded objects",
           "embed": "embedded objects", "video": "a video player", "audio": "an audio player"}
COLORS = {"white": "#ffffff", "black": "#000000", "red": "#ff0000", "gray": "#808080", "grey": "#808080", "navy": "#000080", "blue": "#0000ff", "green": "#008000",
          "orange": "#ffa500", "teal": "#008080", "purple": "#800080", "yellow": "#ffff00", "silver": "#c0c0c0", "maroon": "#800000", "olive": "#808000", "lime": "#00ff00",
          "aqua": "#00ffff", "pink": "#ffc0cb", "gold": "#ffd700", "tomato": "#ff6347", "crimson": "#dc143c", "darkgray": "#a9a9a9", "lightgray": "#d3d3d3",
          "darkblue": "#00008b", "darkgreen": "#006400", "whitesmoke": "#f5f5f5", "beige": "#f5f5dc", "ivory": "#fffff0"}

# The tags each email tool fills in. Other tools' tags would reach readers as code.
TAGS = {
    "mailchimp": r"\*\|[^|*\n]{1,60}\|\*",
    "klaviyo": r"\{%\s*(?:unsubscribe|manage_preferences|web_view)\w*(?:\s[^%]*)?%\}|\{\{\s*(?:first_name|last_name|email|person|organization|event)\b[^{}]*\}\}",
    "hubspot": r"\{\{\s*(?:contact|company|content|site_settings|subscription_name|unsubscribe_link|unsubscribe_link_all|view_as_page_url|owner)\b[^{}]*\}\}",
    "sendgrid": r"\{\{\{\s*unsubscribe(?:_preferences)?\s*\}\}\}|\{\{\s*insert\s[^{}]*\}\}|\{\{\s*Sender_\w+\s*\}\}|\{\{\s*(?:first_name|last_name|email)\s*\}\}",
    "brevo": r"\{\{\s*(?:contact\.[A-Z0-9_]+|unsubscribe|update_profile|mirror|params\.\w+)\b[^{}]*\}\}",
    "marketo": r"\{\{\s*(?:lead|company|system|my|campaign|program|trigger)\.[^{}]*\}\}",
    "generic": r"\{\{\s*(?:first_name|last_name|company|unsubscribe_url|preferences_url)\s*\}\}",
}
CALLED = {"hubspot": "HubSpot", "sendgrid": "SendGrid", "generic": "Sendoff"}
# What each tool's own code looks like. A tag that fits but is not listed above may be a field of the person's own.
SHAPE = {"mailchimp": r"\*\|.+\|\*", "klaviyo": r"\{\{[^{].*\}\}|\{%.+%\}", "hubspot": r"\{\{[^{].*\}\}|\{%.+%\}", "brevo": r"\{\{[^{].*\}\}|\{%.+%\}",
         "sendgrid": r"\{\{.+\}\}", "marketo": r"\{\{\w+\..+\}\}", "generic": r"(?!)"}
UNSUBSCRIBE = re.compile(r"unsub|opt[ -]?out|se d[\u00e9e]sabonner|d[\u00e9e]sinscri|abmelden|abbestell|darse de baja|cancelar (?:la |a )?(?:suscripci|inscri|assinatura)|"
                         r"descadastr|disiscri|annulla (?:l')?iscrizione|afmeld|uitschrijv|avregistr|avslut|wypisz|\u043e\u0442\u043f\u0438\u0441|\u914d\u4fe1\u505c\u6b62|\u9000\u8ba2|\u9000\u8a02", re.I)
ANY_TAG = re.compile(r"\*\|[^|*\n]{1,60}\|\*|\{\{\{[^{}]{1,120}\}\}\}|\{\{[^{}]{1,120}\}\}|\{%[^%]{1,120}%\}|%%[^%\n]{1,60}%%")
UNFINISHED = re.compile(r"lorem ipsum|\bTODO\b|\bTBC\b|\bTBD\b|\bXX+\b|\[(?:your|the|name|first ?name|date|day|time|link|number|price|phone|company|insert|add|who|what|when|where|city|title)\b[^\][]{0,50}\]|(?<![{$])\$?\{(?:first|last|full|user|company)[ _]?\w*\}(?!\})|<<\w[\w ]{0,40}>>|\bINSERT[ _]\w+", re.I)
GAP = re.compile(r"\b(?:Hi|Hello|Hey|Dear)(?:\s+,|\s+(?:undefined|null|None)\b)|\$undefined\b|\bundefined\b", re.I)


def rgb(value):
    v = COLORS.get(str(value).strip().lower(), str(value).strip().lower())
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", v)
    if m:
        c = m.group(1) if len(m.group(1)) == 6 else "".join(x * 2 for x in m.group(1))
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgb\(\s*(\d+)\D+(\d+)\D+(\d+)\s*\)", v)
    return tuple(min(255, int(x)) for x in m.groups()) if m else None


def contrast(a, b):
    def light(c):
        p = [(x / 255 / 12.92) if x / 255 <= 0.03928 else ((x / 255 + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def style_of(attrs):
    out = {}
    for part in (attrs.get("style") or "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip().lower()] = v.replace("!important", "").strip()
    return out


class Reader(HTMLParser):
    def __init__(self, rules=None):
        super().__init__(convert_charrefs=True)
        self.stack = [{"tag": "", "color": (0, 0, 0), "bg": (255, 255, 255), "size": 16.0, "bold": False, "hidden": False}]
        self.words, self.images, self.links, self.found = [], [], [], set()
        self.title, self.hidden, self.faint, self.small, self.layout, self.widest = "", [], {}, set(), set(), 0
        self.has_table = self.has_lang = False
        self.link = None
        self.rules = rules or {}

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        up, st = self.stack[-1], {}
        for name in a.get("class", "").split():
            st.update(self.rules.get(name, {}))
        st.update(style_of(a))
        now = dict(up, tag=tag)
        if tag in BLOCKED:
            self.found.add(tag)
        if tag == "link" and "stylesheet" in a.get("rel", "").lower():
            self.found.add("web font" if "fonts." in a.get("href", "") else "stylesheet")
        self.has_table |= tag == "table"
        self.has_lang |= tag == "html" and bool(a.get("lang"))
        back = st.get("background-color") or a.get("bgcolor") or st.get("background")
        if back and back.strip().lower() not in ("none", "transparent", "inherit"):
            # a color this check cannot read counts as unknown, never as white
            now["bg"] = rgb(back) or next((rgb(w) for w in re.findall(r"#[0-9a-fA-F]{3,6}\b|rgb\([^)]*\)|[a-z]+", back) if rgb(w)), None)
        if "url(" in st.get("background", "") + st.get("background-image", ""):
            self.layout.add("background pictures")
            now["bg"] = None
        if st.get("color") and st["color"].lower() != "inherit":
            now["color"] = rgb(st["color"])
        size = re.search(r"(\d+(?:\.\d+)?)px", st.get("font-size") or st.get("font", ""))
        if size:
            now["size"] = float(size.group(1))
        weight = st.get("font-weight") or st.get("font", "")
        now["bold"] = bool(re.search(r"\bbold|[6-9]00\b", weight)) or tag in ("b", "strong", "h1", "h2", "h3") and "normal" not in weight or (up["bold"] and "normal" not in weight)
        now["hidden"] = up["hidden"] or "none" in st.get("display", "") or any(re.fullmatch(r"0(?:px|\.0*)?", st.get(k, "")) for k in ("max-height", "font-size", "opacity")) or st.get("visibility") == "hidden"
        if re.search(r"flex|grid", st.get("display", "")):
            self.layout.add("flex or grid layout")
        if st.get("position") in ("absolute", "fixed", "sticky"):
            self.layout.add("positioned layers")
        wide = a.get("width", "") if tag in ("table", "img", "td") else ""
        if wide.isdigit():
            self.widest = max(self.widest, int(wide))
        if tag == "img" and not now["hidden"] and a.get("width") != "1" and a.get("height") != "1":
            self.images.append(a)
            if self.link is not None:
                self.link["words"] += " " + a.get("alt", "")
        if tag == "a":
            self.link = {"href": a.get("href", "").strip(), "words": "", "before": " ".join(self.words[-2:])[-60:]}
            self.links.append(self.link)
        if tag not in VOID:
            self.stack.append(now)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "a":
            self.link = None
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        now, text = self.stack[-1], re.sub(r"[\s\u00a0\u034f\u200c\ufeff]+", " ", data).strip()
        if not text or now["tag"] in ("style", "script"):
            return
        if now["tag"] == "title":
            self.title += text
            return
        if now["hidden"]:
            self.hidden.append(text)
            return
        self.words.append(text)
        if self.link is not None:
            self.link["words"] += " " + text
        if now["bg"] and now["color"] and re.search(r"\w", text):
            ratio, big = contrast(now["color"], now["bg"]), now["size"] >= 24 or now["size"] >= 18.6 and now["bold"]
            if ratio < (3 if big else 4.5):
                self.faint.setdefault(text[:40], int(ratio * 10) / 10)
        if now["size"] < 12:
            self.small.add(text[:40])


MONTHS = "january february march april may june july august september october november december".split()
DAYS = "monday tuesday wednesday thursday friday saturday sunday".split()


def odd_dates(text, today):
    """Dates on another weekday than the email says, and dates that have passed."""
    month = "((?:" + "|".join(m[:3].title() + (f"(?:{m[3:]})?" if len(m) > 3 else "") + "|" + m[:3].upper() + (f"(?:{m[3:].upper()})?" if len(m) > 3 else "") for m in MONTHS) + r")\b\.?|Sept\b\.?)"
    day, year = r"(\d{1,2})(?:st|nd|rd|th)?\b(?!:\d|\s*%)", r"(?:,?\s+(20\d\d)\b)?"
    name = r"([Mm]on|[Tt]ues?|[Ww]ed(?:nes)?|[Tt]hu(?:rs)?|[Ff]ri|[Ss]at(?:ur)?|[Ss]un)(?:day)?\b\.?"
    before, after = rf"(?:\b{name},?\s+(?:the\s+)?)?\b", rf"(?:,?\s*\(?\b{name}\)?)?"
    wrong, past, seen = [], [], set()
    for pattern, flip in ((before + month + r"\s+" + day + year + after, False), (before + day + r"\s+(?:of\s+)?" + month + year + after, True)):
        for m in re.finditer(pattern, text):
            first_name, one, two, said_year, last_name = m.groups()
            number, called = (one, two) if flip else (two, one)
            named = first_name or last_name
            shown = re.sub(r"\s+", " ", m.group(0)).strip(" ,(")
            index = next(i for i, x in enumerate(MONTHS, 1) if x.startswith(called.lower()[:3]))
            options = []
            for y in ([int(said_year)] if said_year else [today.year - 1, today.year, today.year + 1]):
                try:
                    options.append(dt.date(y, index, int(number)))
                except ValueError:
                    pass
            if not options:
                wrong.append(f'"{shown}" is not a real date.')
                continue
            when = next((d for d in options if (d - today).days >= -60), options[-1])
            real = DAYS[when.weekday()]
            if (when, bool(named)) in seen:
                continue
            seen.add((when, bool(named)))
            if named and not real.startswith(named.lower()[:3]):
                wrong.append(f'"{shown}" falls on a {real.title()} in {when.year}. Change the day or the date.')
            elif when < today and not (said_year and (today - when).days > 60):
                past.append(f'"{shown}" has passed. That is fine if the email looks back.')
    return list(dict.fromkeys(wrong)), list(dict.fromkeys(past))


def style_rules(source):
    """The colors that a <style> block gives to a class, so that they are not taken for the default ones."""
    rules = {}
    for block in re.findall(r"<style[^>]*>(.*?)</style>", source, re.I | re.S):
        block = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", re.sub(r"/\*.*?\*/", "", block, flags=re.S))
        for names, body in re.findall(r"([^{}]+)\{([^{}]*)\}", block):
            wanted = {k: v for k, v in style_of({"style": body}).items() if k in ("color", "background", "background-color", "font-size", "font-weight", "display")}
            for name in re.findall(r"(?:^|,)\s*(?:[a-z0-9]+)?\.([\w-]+)\s*(?=,|$)", names.strip()):
                rules.setdefault(name, {}).update(wanted)
    return rules


def check(source, subject=None, preheader=None, provider=None, personal=False, today=None):
    r = Reader(style_rules(source))
    r.feed(source)
    today = today or dt.date.today()
    stop, look, fine = [], [], []
    subject = r.title if subject is None else subject
    preheader = " ".join(r.hidden) if preheader is None else preheader
    text = " ".join(r.words)
    everything = html.unescape(source)
    clean = lambda s: re.sub(r"\s+", " ", ANY_TAG.sub(" ", s)).strip()

    said = ANY_TAG.sub("_", f"{subject} {preheader} {text}")

    # words
    if not subject.strip():
        stop.append("There is no subject.")
    else:
        shown = re.sub(r"\*\|(?:IF|IFNOT):.*?\|\*.*?(?:\*\|ELSE:\|\*(.*?))?\*\|END:IF\|\*", lambda m: m.group(1) or "", subject)
        n = len(re.sub(r"\{%.*?%\}", "", ANY_TAG.sub(lambda m: "" if m.group(0).startswith("{%") else "Name", shown)))
        (look if n > 60 else fine).append(f"The subject has {n} characters." + (" Phones cut it at about 40, so put the point first." if n > 60 else ""))
        if len(re.findall(r"[A-Z]", subject)) > 8 and subject.upper() == subject:
            look.append("The subject is all capitals, which reads as shouting.")
        if re.search(r"[!?]{2,}", subject):
            look.append("The subject has repeated exclamation or question marks.")
    if not preheader.strip():
        look.append("There is no preview text, so inboxes will show the first words of the email.")
    for m in dict.fromkeys(x.group(0) for x in UNFINISHED.finditer(said)):
        stop.append(f'"{m}" looks unfinished.')
    for m in dict.fromkeys(x.group(0) for x in GAP.finditer(said)):
        stop.append(f'"{m}" looks like a name that did not fill in.')
    wrong, past = odd_dates(clean(f"{subject}. {preheader}. {text}"), today)
    stop += wrong
    look += past

    # merge fields
    tags = list(dict.fromkeys(ANY_TAG.findall(f"{subject} {preheader} {everything}")))
    if provider and provider in TAGS:
        name = CALLED.get(provider, provider.title())
        fits = lambda tool, tag: re.fullmatch(TAGS[tool], tag, re.I if tool in ("hubspot", "marketo") else 0)
        for t in tags:
            if fits(provider, t):
                continue
            others = [k for k in TAGS if k not in (provider, "generic") and fits(k, t)]
            if others or not re.fullmatch(SHAPE[provider], t, re.S):
                stop.append(f"{t} is not a {name} tag, so readers would see it as code." + (f" It belongs to {CALLED.get(others[0], others[0].title())}." if len(others) == 1 else ""))
            elif not re.match(r"\{%\s*(?:if|elif|else|endif|for|endfor|with|endwith)\b|\{\{[#/]|\{\{\s*else\b", t):
                look.append(f"{t} is not a tag this check knows. Make sure your {name} account has it.")
    else:
        kinds = [k for k in ("mailchimp", "marketo", "generic") if any(re.fullmatch(TAGS[k], t) for t in tags)]
        if tags:
            look.append(f"The email has {len(tags)} merge field{'s' if len(tags) > 1 else ''}, such as {tags[0]}. Name your email tool to check them." if kinds != ["generic"]
                        else f"The merge fields, such as {tags[0]}, are Sendoff's own. Build the email for your email tool so it can fill them in.")

    # links and pictures
    for l in r.links:
        words, href = l["words"].strip() or "a picture", l["href"]
        shown = re.fullmatch(r"(?:https?://)?((?:[\w-]+\.)+[a-z]{2,})(?:/\S*)?", words, re.I)
        goes = re.match(r"https?://([^/?#:]+)", href, re.I)
        if shown and goes and re.sub(r"^www\.", "", shown.group(1).lower()) != re.sub(r"^www\.", "", goes.group(1).lower()):
            look.append(f'A link shows {shown.group(1)} but opens {goes.group(1)}. Readers and spam filters distrust that.')
        if not href or href == "#" or re.match(r"javascript:", href, re.I) or re.fullmatch(r"(?:https?://|mailto:|tel:)", href, re.I):
            stop.append(f'"{words[:50]}" has no link.')
        elif ANY_TAG.search(href):
            continue
        elif re.match(r"https?://(?:[\w-]+\.)*(?:example\.(?:com|org|net)|[\w-]+\.example|localhost|your-?(?:website|domain|company|site|brand)\.\w+)\b", href, re.I):
            stop.append(f'"{words[:50]}" still links to an example address.')
        elif href.lower().startswith("http://"):
            look.append(f'"{words[:50]}" links to a page without https.')
        elif not re.match(r"(?:https://|mailto:|tel:)", href, re.I):
            stop.append(f'"{words[:50]}" has a link that will not open: {href[:50]}')
        elif re.match(r"https?://(?:staging|dev|test|preview)[.-]", href, re.I):
            look.append(f'"{words[:50]}" links to what looks like a test site.')
        if words.lower() in ("click here", "here", "link", "read more", "learn more"):
            look.append(f'A link says only "{words}". Say where it goes.')
    for i, im in enumerate(r.images, 1):
        src, name = im.get("src", ""), im.get("alt") or f"picture {i}"
        if not src.lower().startswith("https://") and not ANY_TAG.search(src):
            stop.append(f'"{name[:50]}" is not a hosted https picture, so many inboxes will not show it.')
        elif re.search(r"\.(svg|webp|avif)(?:$|\?)", src, re.I):
            look.append(f'"{name[:50]}" is a {re.search(r"(svg|webp|avif)", src, re.I).group(1).upper()} file. Use JPG, PNG or GIF, because some inboxes, Outlook among them, cannot show it.')
        if not im.get("alt", "").strip():
            look.append(f"Picture {i} has no description (alt).")
        elif re.fullmatch(r"[\w -]+\.(?:jpe?g|png|gif|webp)|(?:image|img|picture|photo|untitled)[ _-]?\d*", im["alt"].strip(), re.I):
            look.append(f'The description of picture {i} is only "{im["alt"].strip()}". Say what is in it.')
    if r.images and len(clean(text).split()) < 20:
        look.append("The email is nearly all pictures. People who block pictures will see almost nothing.")

    # what inboxes allow
    kb = len(source.encode("utf-8")) / 1024
    if kb > 102:
        stop.append(f"The HTML is {kb:.0f} KB. Gmail cuts emails off at 102 KB, which can hide the unsubscribe link.")
    else:
        (look if kb > 90 else fine).append(f"The HTML is {kb:.0f} KB. Gmail cuts emails off at 102 KB.")
    blocked = sorted({BLOCKED[t] for t in r.found if t in BLOCKED})
    if blocked:
        stop.append(f"It uses {', '.join(blocked)}, which most inboxes remove or block." + (" Show a picture that opens the video on a web page instead." if "video" in r.found else ""))
    if "web font" in r.found:
        look.append("It loads a web font. Most inboxes ignore it and use the next font in the list, so make sure that one looks fine too.")
    if "stylesheet" in r.found or re.search(r"@import", source, re.I):
        look.append("It loads styles from another file. Many inboxes ignore that, so put the styles in the email.")
    if r.layout:
        look.append(f"It uses {', '.join(sorted(r.layout))}, which Outlook on Windows does not show as designed.")
    if not r.has_table and len(source) > 1500:
        look.append("The layout is not built with tables, so older Outlook may show it out of place.")
    if r.widest > 700:
        look.append(f"A part is {r.widest} pixels wide. About 600 fits most inboxes.")
    if r.faint:
        worst = min(r.faint, key=r.faint.get)
        look.append(f'{len(r.faint)} piece{"s" if len(r.faint) > 1 else ""} of text {"are" if len(r.faint) > 1 else "is"} hard to read on the color behind. The faintest is "{worst}", at {r.faint[worst]} to 1. Aim for 4.5.')
    if r.small:
        look.append(f'Some text is smaller than 12 pixels, such as "{sorted(r.small)[0]}".')
    if not r.has_lang:
        look.append("The email does not say its language (lang), which screen readers use.")

    # the law
    unsub = [l for l in r.links if UNSUBSCRIBE.search(f"{l['words']} {l['href']}") or UNSUBSCRIBE.search(l["before"]) and len(l["words"].strip()) < 25]
    works = [l for l in unsub if ANY_TAG.search(l["href"]) or re.match(r"(?:https?://[^/\s]|mailto:\S)", l["href"], re.I)]
    block_tag = re.search(r"\{%\s*unsubscribe\b[^%]*%\}|<%\s*asm_\w*unsubscribe", everything)
    if not personal:
        lang = re.search(r"<html[^>]*\slang=[\"']?([a-z]{2})", source, re.I)
        if works or block_tag:
            fine.append("It has an unsubscribe link.")
        elif not unsub and lang and lang.group(1).lower() != "en" and r.links:
            look.append("No unsubscribe link was found by its words. This check does not know them in every language, so look for it yourself.")
        elif not unsub:
            stop.append("There is no unsubscribe link. Marketing email needs one.")
        address_tag = re.search(r"ADDRESS|address|Sender_", " ".join(tags))
        if not address_tag and not re.search(r"\d", clean(text)[-220:]):
            look.append("No postal address was found at the end. Marketing email in the US and many other places must show one.")
    cannot = ["whether your domain is set up for sending (SPF, DKIM and DMARC)", "whether the links open the right pages", "how it looks in each inbox, so send yourself a test"]
    if not personal:
        cannot[0:0] = ["whether everyone on the list agreed to get it", "whether the postal address is right", "whether your email tool adds the one-click unsubscribe header that Gmail and Yahoo ask of bulk senders"]
    dedupe = lambda items: list(dict.fromkeys(items))
    return {"must_fix": dedupe(stop), "look_at": dedupe(look), "fine": fine, "cannot_see": cannot}


def main():
    ap = argparse.ArgumentParser(description="Check the HTML of an email before it is sent.")
    ap.add_argument("file")
    ap.add_argument("--subject")
    ap.add_argument("--preheader")
    ap.add_argument("--provider", choices=sorted(TAGS))
    ap.add_argument("--personal", action="store_true", help="a one-to-one email, which needs no unsubscribe link")
    ap.add_argument("--today", type=dt.date.fromisoformat)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        source = Path(a.file).read_bytes().decode("utf-8-sig", "replace")
    except OSError as e:
        sys.exit(f"Stopped: could not read {a.file}. {e.strerror or e}")
    result = check(source, a.subject, a.preheader, a.provider, a.personal, a.today)
    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for title, key in (("Fix before sending", "must_fix"), ("Look at", "look_at"), ("Fine", "fine"), ("This check cannot see", "cannot_see")):
            if result[key]:
                print(f"{title}:")
                print("\n".join(f"  - {x}" for x in result[key]))
    sys.exit(1 if result["must_fix"] else 0)


if __name__ == "__main__":
    main()
