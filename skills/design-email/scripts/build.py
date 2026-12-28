#!/usr/bin/env python3
"""Turn an email written as JSON into email-safe HTML, in one of ten templates.

  build.py gallery email.json --out gallery.html            all ten looks side by side
  build.py build email.json --template film --out email.html  the HTML to paste into an email tool

Options: --brand brand.json, --provider klaviyo|mailchimp|hubspot|sendgrid|brevo|marketo|generic,
--preview preview.html (for looking at only).

Python 3.8 or newer, standard library only. Reads and writes local files and nothing else.
"""
import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# ---------------------------------------------------------------- colors

THEMES = {
    "ocean": {"accent": "#0f6f8f", "deep": "#0f3a4e", "bg": "#e6f1f3", "pop": "#ffc629"},
    "ember": {"accent": "#b83a1b", "deep": "#4a1a10", "bg": "#fbeee8", "pop": "#ffb199"},
    "moss": {"accent": "#2f6d4a", "deep": "#173b28", "bg": "#eaf2ec", "pop": "#cde87a"},
    "ink": {"accent": "#26262b", "deep": "#17171a", "bg": "#efeff1", "pop": "#e2e2e6"},
    "violet": {"accent": "#5b47a5", "deep": "#2c2159", "bg": "#efecf8", "pop": "#f4b6d2"},
}
FONTS = {
    "clean": "Arial, Helvetica, sans-serif",
    "classic": "Georgia, 'Times New Roman', serif",
    "friendly": "Verdana, Geneva, sans-serif",
}


def rgb(color):
    c = color.lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def mix(a, b, share):
    """share = 0 gives a, 1 gives b."""
    return "#" + "".join("%02x" % round(x + (y - x) * share) for x, y in zip(rgb(a), rgb(b)))


def luminance(color):
    parts = [(v / 255 / 12.92) if v / 255 <= 0.03928 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in rgb(color)]
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def darken_until(color, ground, ratio=4.5):
    """The color itself, or the first darker shade that can be read on the ground."""
    for step in range(0, 21):
        shade = mix(color, "#000000", step / 20)
        if contrast(shade, ground) >= ratio:
            return shade
    return "#000000"


def on(ground, *choices):
    """The first choice that can be read on the ground, or whichever of black and white reads better."""
    for c in choices:
        if contrast(c, ground) >= 4.5:
            return c
    return max(("#ffffff", "#000000"), key=lambda c: contrast(c, ground))


def palette(theme, brand):
    base = dict(THEMES[theme])
    given = {k: v for k, v in brand["colors"].items() if v}
    for key, value in given.items():
        if not re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", str(value)):
            fail(f'The brand color "{key}" must look like #0f6f8f, not "{value}".')
    if given.get("accent"):
        accent = "#" + "".join("%02x" % v for v in rgb(given["accent"]))
        bright = contrast(accent, "#111111") >= 7
        base = {"accent": accent, "deep": darken_until(mix(accent, "#14141c", 0.72), "#ffffff", 9),
                "bg": mix(accent, "#ffffff", 0.91), "pop": accent if bright else mix(accent, "#ffffff", 0.62)}
    base.update({k: v for k, v in given.items() if k in base and k != "accent"})
    base["deep"] = darken_until(base["deep"], "#ffffff", 9)
    base["link"] = darken_until(base["accent"], "#ffffff", 4.5)
    return base


# ---------------------------------------------------------------- templates

# hero: the first parts that share one colored ground. lead: the picture comes before the headline.
# raise: the picture sits right under the headline. center: words in the middle.
TEMPLATES = [
    {"id": "spotlight", "name": "Spotlight", "desc": "Dark opening, big headline", "theme": "ocean", "font": "clean",
     "hero": ["brand", "heading", "video", "image"], "raise": True, "pad": 40, "size": 40, "weight": "bold", "radius": 99,
     "fits": r"launch|\bnew\b|announc|introduc|release|\bapp\b|film|video"},
    {"id": "film", "name": "Film first", "desc": "Picture edge to edge, words centered", "theme": "moss", "font": "clean",
     "lead": True, "center": True, "pad": 44, "size": 36, "weight": "bold", "radius": 99,
     "fits": r"film|video|watch|launch|story|case study"},
    {"id": "cards", "name": "Cards", "desc": "Each part on its own card", "theme": "violet", "font": "clean",
     "pad": 28, "size": 30, "weight": "bold", "radius": 10, "fits": r"newsletter|update|stories|digest|recap|tips|features?"},
    {"id": "editorial", "name": "Editorial", "desc": "Magazine style, numbered points", "theme": "ink", "font": "classic",
     "center": True, "pad": 48, "size": 40, "weight": "normal", "radius": 0,
     "fits": r"newsletter|stories|digest|recap|case study|holiday|thank"},
    {"id": "bold", "name": "Big statement", "desc": "One huge line on a bright ground", "theme": "ocean", "font": "clean",
     "hero": ["brand", "heading"], "pad": 40, "size": 54, "weight": "bold", "radius": 0,
     "fits": r"offer|% off|\bsale\b|discount|deadline|last chance|ends|price|hiring|reminder"},
    {"id": "invite", "name": "Invitation", "desc": "Framed, with the date up front", "theme": "violet", "font": "classic",
     "center": True, "pad": 44, "size": 36, "weight": "normal", "radius": 4,
     "fits": r"invit|event|clinic|webinar|workshop|seat|join us|register|rsvp|meetup|session"},
    {"id": "steps", "name": "Step by step", "desc": "Points as a numbered path", "theme": "moss", "font": "clean",
     "pad": 44, "size": 32, "weight": "bold", "radius": 8, "needs": "points",
     "fits": r"how to|steps?|welcome|onboard|get started|guide|set ?up|tips|ways"},
    {"id": "night", "name": "Night", "desc": "Dark from top to bottom", "theme": "violet", "font": "clean", "dark": True,
     "raise": True, "pad": 40, "size": 40, "weight": "bold", "radius": 99, "fits": r"film|video|launch|premiere|tonight|teaser"},
    {"id": "letter", "name": "Letter", "desc": "Reads like a note from a person", "theme": "ember", "font": "classic",
     "pad": 48, "size": 24, "weight": "normal", "radius": 4, "width": 540,
     "fits": r"sorry|apolog|thank|note|personal|renew|feedback|survey|notice|change to"},
    {"id": "classic", "name": "Clean banner", "desc": "Simple logo bar and one column", "theme": "ocean", "font": "clean",
     "pad": 32, "size": 30, "weight": "bold", "radius": 6, "fits": r"notice|maintenance|update|invoice|closes|policy"},
]
BY_ID = {t["id"]: t for t in TEMPLATES}


def find_template(name):
    key = re.sub(r"[^a-z]", "", str(name).lower())
    for t in TEMPLATES:
        if key in (t["id"], re.sub(r"[^a-z]", "", t["name"].lower())):
            return t
    fail(f'There is no template "{name}". Choose from: ' + ", ".join(t["name"] for t in TEMPLATES) + ".")


def rank(email):
    """Every template, the best fit first."""
    said = " ".join([str(email.get("about") or ""), str(email.get("subject") or "")])
    has = {b["type"] for b in email["blocks"]}
    scored = []
    for i, t in enumerate(TEMPLATES):
        n = 5 if re.search(t["fits"], said, re.I) else 0
        n += 2 if "video" in has and (t.get("lead") or t.get("raise")) else 0
        n += 2 if t["id"] == "steps" and "points" in has else 0
        n -= 9 if t.get("needs") and t["needs"] not in has else 0
        n += 4 if t["id"] == "letter" and re.search(r"thank|sorry|apolog", said, re.I) else 0
        n -= 4 if t["id"] == "invite" and not first_date(email) else 0
        n -= 4 if t["id"] == "film" and not has & {"video", "image"} else 0
        scored.append((-n, i, t))
    return [t for _, _, t in sorted(scored, key=lambda x: x[:2])]


# ---------------------------------------------------------------- merge fields

# How each email tool writes a person's details. FALLBACK stands for the word shown when the detail is missing.
# None means the tool has no standard field, so the person has to name their own.
PROVIDERS = {
    "generic": {"first_name": "{{first_name}}", "last_name": "{{last_name}}", "company": "{{company}}",
                "unsubscribe": "{{unsubscribe_url}}", "preferences": "{{preferences_url}}"},
    "klaviyo": {"first_name": "{{ first_name|default:'FALLBACK' }}", "last_name": "{{ last_name|default:'FALLBACK' }}",
                "company": None, "unsubscribe": "{% unsubscribe_link %}", "preferences": "{% manage_preferences_link %}"},
    "mailchimp": {"first_name": "*|IF:FNAME|**|FNAME|**|ELSE:|*FALLBACK*|END:IF|*",
                  "last_name": "*|IF:LNAME|**|LNAME|**|ELSE:|*FALLBACK*|END:IF|*",
                  "company": None, "unsubscribe": "*|UNSUB|*", "preferences": "*|UPDATE_PROFILE|*"},
    "hubspot": {"first_name": "{{ contact.firstname }}", "last_name": "{{ contact.lastname }}", "company": "{{ contact.company }}",
                "unsubscribe": "{{ unsubscribe_link }}", "preferences": None, "no_fallback": True},
    "sendgrid": {"first_name": "{{insert first_name 'default=FALLBACK'}}", "last_name": "{{insert last_name 'default=FALLBACK'}}",
                 "company": None, "unsubscribe": "{{{unsubscribe}}}", "preferences": "{{{unsubscribe_preferences}}}"},
    "brevo": {"first_name": "{{ contact.FIRSTNAME }}", "last_name": "{{ contact.LASTNAME }}", "company": None,
              "unsubscribe": "{{ unsubscribe }}", "preferences": "{{ update_profile }}", "no_fallback": True},
    "marketo": {"first_name": "{{lead.First Name:default=FALLBACK}}", "last_name": "{{lead.Last Name:default=FALLBACK}}",
                "company": "{{Company.Company Name}}", "unsubscribe": "{{system.unsubscribeLink}}", "preferences": None},
}
HUBSPOT_ADDRESS = ("{{ site_settings.company_name }}, {{ site_settings.company_street_address_1 }}, {{ site_settings.company_city }}, "
                   "{{ site_settings.company_state }} {{ site_settings.company_zip }}, {{ site_settings.company_country }}")
CALLED = {"generic": "any email tool", "hubspot": "HubSpot", "sendgrid": "SendGrid"}
FALLBACK = {"first_name": "there", "last_name": "", "company": "your team"}
FIELD = re.compile(r"\{\{\s*(\w+)\s*(?:\|\s*([^{}|]*?)\s*)?\}\}")


class Context:
    def __init__(self, provider="generic", preview=False):
        self.provider, self.tags, self.preview, self.notes = provider, PROVIDERS[provider], preview, []
        self.name = CALLED.get(provider, provider.title())

    def note(self, text):
        if text not in self.notes:
            self.notes.append(text)

    def fields(self, text, plain=False):
        """{{first_name}} or {{first_name|friend}} becomes the email tool's own tag, or the fallback word in a preview."""
        def swap(m):
            key, other = m.group(1), m.group(2)
            if key in ("unsubscribe_url", "preferences_url"):
                return self.link(key[:-4]) or self.link("unsubscribe")
            if key not in FALLBACK:
                self.note(f"{m.group(0)} is not a field this plugin knows. It was left as it is, so check it in your email tool.")
                return m.group(0)
            word = FALLBACK[key] if other is None else html.unescape(other)
            shown = word if plain else html.escape(word, quote=False)
            if self.preview:
                return shown
            tag = self.tags[key]
            if not tag:
                self.note(f"{self.name} has no standard tag for {key}. The email says \"{word}\" there. Tell me the name of your own field to use it.")
                return shown
            if "FALLBACK" not in tag and word and self.provider != "generic":
                self.note(f"For {self.name}, set the word shown when {key.replace('_', ' ')} is missing (\"{word}\") in {self.name} itself.")
            return tag.replace("FALLBACK", re.sub(r"[\"'{}|*%]", "", shown))
        return FIELD.sub(swap, text)

    def url(self, value):
        """A link that is safe to put in an attribute, with merge fields turned into the tool's tags, or None."""
        good = clean_url(value)
        return self.fields(esc(good)) if good else None

    def link(self, which):
        return "#" if self.preview else self.tags[which]


# ---------------------------------------------------------------- words

class Cleaner(HTMLParser):
    """Keeps simple formatting and safe links. Everything else becomes plain words."""
    KEEP = {"b", "strong", "i", "em", "u", "ul", "ol", "li"}

    def __init__(self, link, note):
        super().__init__(convert_charrefs=True)
        self.out, self.open, self.link, self.note = [], [], link, note

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.out.append("<br>")
        elif tag in ("p", "div") and self.out:
            self.out.append("<br><br>")
        elif tag == "a":
            given = dict(attrs).get("href") or ""
            href = clean_url(given)
            if href:
                self.out.append(f'<a href="{esc(href)}" style="color:{self.link};text-decoration:underline">')
                self.open.append("a")
            else:
                self.note(f'The link "{given[:60]}" does not work, so its words are there without a link. Links start with https://.')
        elif tag in self.KEEP:
            style = {"ul": ' style="margin:0;padding:0 22px"', "ol": ' style="margin:0;padding:0 22px"', "li": ' style="margin:0 0 6px"'}.get(tag, "")
            self.out.append(f"<{tag}{style}>")
            self.open.append(tag)

    def handle_endtag(self, tag):
        if tag in self.open:
            while self.open:
                last = self.open.pop()
                self.out.append(f"</{last}>")
                if last == tag:
                    break

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))

    def result(self):
        self.out += [f"</{t}>" for t in reversed(self.open)]
        return "".join(self.out)


# A "<" is markup only where it opens or closes a real tag. Anywhere else, as in "under <5 minutes", it is part of the words.
REAL_TAG = (r"/?(?:a|b|strong|i|em|u|s|br|ul|ol|li|p|div|span|font|h[1-6]|img|table|tbody|thead|tr|td|th|button|center|small|big|sup|sub|code|mark|blockquote|section|hr)"
            r"(?:\s[^<>]*)?/?>")
UNSEEN = re.compile(r"<(script|style|iframe|object|title|template)\b[^>]*>.*?</\1\s*>|<!--.*?-->", re.I | re.S)


def only_tags(text):
    return re.sub(r"<(?!" + REAL_TAG + ")", "&lt;", UNSEEN.sub("", text), flags=re.I)


def text_of(value):
    if isinstance(value, (list, tuple)):
        return "\n\n".join(text_of(v) for v in value)
    return "" if value is None else str(value)


def rich(text, link, note):
    c = Cleaner(link, note)
    c.feed(only_tags(text_of(text)).replace("\r", "").replace("\n", "<br>"))
    c.close()
    out = re.sub(r"(<[uo]l[^>]*>|</li>)(?:\s|<br>)+(?=<)", r"\1", c.result())
    return re.sub(r"^(?:<br>)+|(?:<br>)+$", "", out)


def plain(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<" + REAL_TAG, " ", only_tags(text_of(text)), flags=re.I))).strip()


def esc(text):
    return html.escape(text_of(text), quote=True)


def clean_url(url):
    """The link, ready to use, or None when it cannot work."""
    url = FIELD.sub(lambda m: re.sub(r"\s+", "", m.group(0)), text_of(url).strip())
    if re.match(r"www\.", url, re.I):
        url = "https://" + url
    url = url.replace(" ", "%20").replace("'", "%27").replace('"', "%22").replace("<", "%3C").replace(">", "%3E")
    whole = re.fullmatch(r"\{\{(?:unsubscribe_url|preferences_url)\}\}", url)
    return url if whole or re.match(r"(?:https?://[^\s/]+|mailto:[^\s@]+@|tel:\+?\d)", url, re.I) else None


MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
MONTH = r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b\.?"


def first_date(email):
    """The date for the ticket on the Invitation template: the first one with a weekday, or else the first one."""
    parts = []
    for b in email["blocks"]:
        parts.append(plain(b.get("text")))
        parts += [plain(i.get(k)) for i in b.get("items") or [] for k in ("title", "text")]
    said = " ".join(parts)
    week = r"(\b(?:mon|tues?|wed(?:nes)?|thu(?:rs)?|fri|sat(?:ur)?|sun)(?:day)?\b\.?,?\s+(?:the\s+)?)?"
    found = []
    for m in re.finditer(week + r"\b" + MONTH + r"\s+(\d{1,2})(?:st|nd|rd|th)?\b(?!:\d|\s*%)", said, re.I):
        found.append((not m.group(1), m.start(), m.group(2), int(m.group(3))))
    for m in re.finditer(week + r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(?:of\s+)?" + MONTH, said, re.I):
        found.append((not m.group(1), m.start(), m.group(3), int(m.group(2))))
    found = [f for f in found if 0 < f[3] < 32 and f[2][0].isupper()]
    if not found:
        return None
    _, _, month, day = min(found)
    return month[:3].title(), day


# ---------------------------------------------------------------- reading the email

# The fields of each part. The first list is what the part understands, the second maps names people write by habit.
KINDS = {
    "brand": (["text"], {"name": "text"}),
    "heading": (["text", "size"], {"content": "text", "title": "text"}),
    "text": (["text"], {"content": "text", "body": "text", "html": "text"}),
    "image": (["src", "alt", "caption", "href"], {"url": "src", "link": "href"}),
    "video": (["src", "alt", "href", "seconds", "label", "caption"], {"url": "href", "link": "href", "thumbnail": "src", "poster": "src", "title": "label"}),
    "button": (["label", "href"], {"text": "label", "title": "label", "url": "href", "link": "href"}),
    "points": (["items"], {"points": "items"}),
    "quote": (["text", "by"], {"content": "text", "author": "by", "name": "by"}),
    "divider": ([], {}),
    "signature": (["text"], {"content": "text", "name": "text"}),
    "footer": (["address", "reason"], {"text": "address"}),
}
ITEM = (["title", "text"], {"heading": "title", "name": "title", "label": "title", "body": "text", "content": "text", "description": "text"})
EMAIL = {"about", "subject", "preheader", "kind", "language", "template", "labels", "blocks"}
FONT_NAMES = {"arial": "clean", "helvetica": "clean", "sans-serif": "clean", "georgia": "classic", "times": "classic", "times new roman": "classic", "serif": "classic", "verdana": "friendly"}


def fail(text):
    sys.exit("Stopped: " + text)


def read_json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        fail(f"{path} is not there.")
    except UnicodeDecodeError:
        fail(f"{path} is not saved as UTF-8. Save it again as UTF-8.")
    except OSError as e:
        fail(f"{path} could not be read. {e.strerror or e}")
    except json.JSONDecodeError as e:
        fail(f"{path} is not valid JSON: {e.msg} on line {e.lineno}.")
    if not isinstance(data, dict):
        fail(f"{path} must hold one JSON object.")
    return data


def write(path, text):
    try:
        Path(path).write_bytes(text.encode("utf-8", "replace"))
    except OSError as e:
        fail(f"{path} could not be written. {e.strerror or e}")


def tidy(part, fields, what, notes):
    """The part with the names this script knows, and a note for every field that does nothing."""
    known, habits = fields
    out = {k: v for k, v in part.items() if k in known or k == "type"}
    for k, v in part.items():
        if k in known or k == "type":
            continue
        if k in habits and habits[k] not in out:
            out[habits[k]] = v
        elif v not in (None, "", [], {}):
            notes.append(f'{what} has a field called "{k}", which does nothing, so what it says is not in the email.')
    return out


def load_brand(path):
    raw = read_json(path) if path else {}
    return tidy_brand(raw)


def tidy_brand(raw):
    brand, notes = dict(raw), []
    colors = brand.get("colors") or {}
    if isinstance(colors, str):
        colors = {"accent": colors}
    if not isinstance(colors, dict):
        fail('"colors" in the brand file must look like { "accent": "#0f6f8f" }.')
    if "accent" not in colors and "primary" in colors:
        colors = dict(colors, accent=colors["primary"])
    for k in colors:
        if k not in ("accent", "deep", "bg", "pop", "primary"):
            notes.append(f'The brand file has a color called "{k}", which does nothing. The names are accent, deep, bg and pop.')
    brand["colors"] = {k: v for k, v in colors.items() if k in ("accent", "deep", "bg", "pop")}
    if isinstance(brand.get("footer"), str):
        brand["footer"] = {"address": brand["footer"]}
    if not isinstance(brand.get("footer"), dict):
        brand["footer"] = {}
    font = text_of(brand.get("font")).strip().lower()
    brand["font"] = FONT_NAMES.get(font, font)
    if font and brand["font"] not in FONTS:
        notes.append(f'"{text_of(raw["font"])}" is not a font that inboxes have. Use clean (Arial), classic (Georgia) or friendly (Verdana). Each design keeps its own font for now.')
    digits = re.search(r"\d+", text_of(brand.get("logo_width")))
    brand["logo_width"] = min(560, max(16, int(digits.group(0)))) if digits else 120
    brand["notes"] = notes
    return brand


def load(path, brand):
    email = read_json(path)
    notes = list(brand.get("notes") or [])
    blocks = email.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        fail("The email needs a list called blocks with at least one part in it.")
    for k in email:
        if k not in EMAIL:
            notes.append(f'The email has a field called "{k}", which does nothing.')
    parts = []
    for i, b in enumerate(blocks, 1):
        if not isinstance(b, dict) or not isinstance(b.get("type"), str) or b["type"] not in KINDS:
            fail(f"Part {i} needs a type. Use one of: " + ", ".join(sorted(KINDS)) + ".")
        what = f"Part {i} ({b['type']})"
        b = tidy(b, KINDS[b["type"]], what, notes)
        if b["type"] == "points":
            if not isinstance(b.get("items"), list) or not b["items"] or not all(isinstance(p, dict) for p in b["items"]):
                fail(f"{what} needs a list called items, each with a title and a text.")
            b["items"] = [tidy(p, ITEM, f"{what}, item {n},", notes) for n, p in enumerate(b["items"], 1)]
        if b["type"] in ("heading", "text", "quote", "signature") and not plain(b.get("text")):
            notes.append(f"{what} has no words.")
        parts.append(b)
    email["blocks"] = parts
    if parts[0]["type"] != "brand" and (brand.get("name") or brand.get("logo_url")):
        parts.insert(0, {"type": "brand"})
    if not any(b["type"] == "footer" for b in parts) and email.get("kind") != "personal":
        parts.append({"type": "footer"})
    said = " ".join([plain(email.get("subject")), plain(email.get("preheader"))] + [plain(v) for b in parts for v in b.values() if isinstance(v, str)]
                    + [plain(v) for b in parts for p in b.get("items") or [] for v in p.values()])
    voice = brand.get("voice") if isinstance(brand.get("voice"), dict) else {}
    for entry in voice.get("avoid") or []:
        word = text_of(entry.get("word") if isinstance(entry, dict) else entry).strip()
        if word and re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", said, re.I):
            say = entry.get("say") if isinstance(entry, dict) else None
            notes.append(f'"{word}" is on the brand\'s list of words to avoid.' + (f' It says to use "{say}".' if say else ""))
    email["notes"] = notes
    return email


def arrange(email, t):
    """The parts in the order this template wants them. The words never change."""
    blocks = [dict(b) for b in email["blocks"]]
    media = next((b for b in blocks if b["type"] in ("video", "image")), None)
    head = next((i for i, b in enumerate(blocks) if b["type"] == "heading"), None)
    if media is None or head is None:
        return blocks
    at = blocks.index(media)
    if t.get("lead") and head < at < head + 4:
        blocks.insert(head, blocks.pop(at))
    elif t.get("raise") and head + 1 < at < head + 4:
        blocks.insert(head + 1, blocks.pop(at))
    elif not t.get("lead") and not t.get("raise") and at < head:
        blocks.insert(head, blocks.pop(at))
    return blocks


# ---------------------------------------------------------------- the HTML

WORDS = {"heading", "text", "button", "signature"}
RTL = {"ar", "he", "fa", "ur"}
LABELS = {
    "en": {"watch": "Watch the video", "unsubscribe": "Unsubscribe", "settings": "Email settings"},
    "de": {"watch": "Video ansehen", "unsubscribe": "Abmelden", "settings": "E-Mail-Einstellungen"},
    "es": {"watch": "Ver el v\u00eddeo", "unsubscribe": "Darse de baja", "settings": "Preferencias de correo"},
    "fr": {"watch": "Voir la vid\u00e9o", "unsubscribe": "Se d\u00e9sabonner", "settings": "Pr\u00e9f\u00e9rences"},
}


def picture_note(ctx, what, src):
    if not text_of(src).lower().startswith("https://"):
        ctx.note(f"{what} is not at an https link ({text_of(src)[:60]}), so inboxes will not show it. Upload it to your email tool or website first.")
    elif re.search(r"\.(?:svg|webp|avif)(?:$|\?)", text_of(src), re.I):
        ctx.note(f"{what} is not a JPG, PNG or GIF. Some inboxes, Outlook among them, will not show it.")


def render(email, brand, t, ctx):
    p = palette(t["theme"], brand)
    font = FONTS.get(brand.get("font"), FONTS[t["font"]])
    language = text_of(email.get("language") or "en").strip() or "en"
    short = language.lower().split("-")[0]
    rtl = short in RTL
    labels = dict(LABELS.get(short) or LABELS["en"])
    if isinstance(email.get("labels"), dict):
        labels.update({k: text_of(v) for k, v in email["labels"].items() if k in labels and v})
    elif short not in LABELS:
        ctx.note('"Unsubscribe" and "Email settings" are in English. Give the words in this language as labels: { "unsubscribe": "...", "settings": "...", "watch": "..." }.')
    for n in email.get("notes") or []:
        ctx.note(n)
    dark, center, pad, tid = t.get("dark"), t.get("center"), t["pad"], t["id"]
    width = t.get("width", 600)
    inner = width - pad * 2 - (20 if tid == "invite" else 0)  # the Invitation frame is 10px a side
    sheet = p["deep"] if dark else "#ffffff"
    ink = "#e9e6ee" if dark else "#24313a"
    mute = "#c9c3d2" if dark else "#4d5c64"
    head = "#ffffff" if dark else p["deep"]
    link = on(p["deep"], p["pop"]) if dark else p["link"]
    blocks = arrange(email, t)
    hero_end = 0
    if t.get("hero"):
        while hero_end < len(blocks) and blocks[hero_end]["type"] in t["hero"]:
            hero_end += 1
    hero_bg = p["pop"] if tid == "bold" else p["deep"]
    hero_ink = on(hero_bg, p["deep"], "#ffffff") if tid == "bold" else "#ffffff"
    start = "right" if rtl else "left"
    align_word = "center" if center else start

    def words(text, color=None):
        return ctx.fields(rich(text, color or link, ctx.note))

    def row(content, ground, style, align=align_word):
        return (f'<tr><td align="{align}" bgcolor="{ground}" style="background-color:{ground};'
                f'font-family:{font};{style}">{content}</td></tr>')

    def gap(height, ground=None):
        bg = f' bgcolor="{ground}"' if ground else ""
        return f'<tr><td{bg} height="{height}" style="height:{height}px;line-height:{height}px;font-size:0">&nbsp;</td></tr>'

    def cell(i, content, flush=False):
        """One part, on the ground its place in the template gives it."""
        b, before, after = blocks[i], blocks[i - 1] if i else None, blocks[i + 1] if i + 1 < len(blocks) else None
        hero = i < hero_end
        ground = hero_bg if hero else sheet
        color = hero_ink if hero else ink
        side = 0 if flush else pad
        up, down = (14 if hero and b["type"] == "heading" else 0), (8 if b["type"] == "points" and tid not in ("editorial", "steps") else 24)
        extra, lead = "", ""
        if tid == "cards":
            joined = before and b["type"] in WORDS and before["type"] in WORDS
            opens = after and b["type"] in WORDS and after["type"] in WORDS
            up = 0 if joined else (14 if flush else 28)
            down = 20 if opens else (14 if flush or b["type"] == "points" else 28)
            side = 14 if flush else pad
            r = lambda on_: 0 if on_ else 14
            extra = f"border-radius:{r(joined)}px {r(joined)}px {r(opens)}px {r(opens)}px;"
            lead = "" if joined else gap(12)
        elif hero and i == hero_end - 1:
            down = 36
        out = lead + row(content, ground, f"padding:{up}px {side}px {down}px;color:{color};font-size:17px;line-height:1.6;{extra}")
        return out + (gap(30, sheet) if hero and i == hero_end - 1 and tid != "cards" else "")

    def button(label, href, small=False):
        if tid in ("spotlight", "night"):
            ground, color, edge = p["pop"], on(p["pop"], p["deep"]), ""
        elif tid == "editorial":
            ground, color, edge = "#ffffff", p["deep"], f"border:2px solid {p['deep']};"
        elif tid == "bold":
            ground, color, edge = p["deep"], "#ffffff", ""
        else:
            ground, edge = p["accent"], ""
            color = on(ground, "#ffffff")
        y, x = (11, 20) if small else (15, 30)
        middle = ' align="center"' if center else ""
        return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"{middle}><tr>'
                f'<td bgcolor="{ground}" align="center" style="background-color:{ground};border-radius:{t["radius"]}px;{edge}mso-padding-alt:{y}px {x}px">'
                f'<a href="{href}" style="display:inline-block;padding:{y}px {x}px;font-family:{font};font-size:16px;line-height:1.3;'
                f'font-weight:bold;color:{color};text-decoration:none">{ctx.fields(esc(label))}</a></td></tr></table>')

    def picture(b, i, href=None):
        flush = tid == "film" or tid == "cards"
        wide = width if tid == "film" else (width - 28 if tid == "cards" else inner)
        src = text_of(b.get("src")).strip()
        square = tid in ("film", "editorial")
        out = ""
        if src:
            out = (f'<img src="{ctx.fields(esc(src))}" width="{wide}" alt="{ctx.fields(esc(b.get("alt")))}" style="display:block;width:100%;max-width:{wide}px;height:auto;border:0;'
                   f'border-radius:{0 if square else 10}px">')
            if href:
                out = f'<a href="{href}" style="text-decoration:none">{out}</a>'
        else:
            out = stand_in(wide)
        edge = pad if tid == "film" else (14 if tid == "cards" else 0)
        cap_color = "#c9d3d8" if dark or (i < hero_end and tid == "spotlight") else mute
        if b["type"] == "video":
            seconds = re.fullmatch(r"(\d{1,5})(?:\.\d+)?\s*s?", text_of(b.get("seconds")).strip())
            clock = f"{int(seconds.group(1)) // 60}:{int(seconds.group(1)) % 60:02d}" if seconds else ""
            label = b.get("label") or labels["watch"]
            text = f'<a href="{href}" style="color:{cap_color};font-weight:bold;text-decoration:underline">&#9654;&#xFE0E; {ctx.fields(esc(label))}</a>' + (f" &nbsp;{clock}" if clock else "")
            if b.get("caption"):
                text += "<br>" + words(b["caption"], cap_color)
        else:
            text = words(b.get("caption"), cap_color)
        if text:
            out += f'<p style="margin:0;padding:10px {edge}px 0;font-size:14px;line-height:1.5;color:{cap_color}">{text}</p>'
        return cell(i, out, flush=flush)

    def stand_in(wide):
        """A strip of the brand's colors, made of table cells, where no picture was given."""
        shades = [p["accent"], p["pop"], p["deep"], p["bg"]]
        order = [[0, 2, 1, 0, 3, 1, 2, 0], [3, 1, 0, 2, 0, 3, 0, 1], [2, 0, 3, 1, 0, 2, 1, 0]]
        rows = "".join("<tr>" + "".join(f'<td width="12.5%" height="56" bgcolor="{shades[k]}" style="background-color:{shades[k]};height:56px;font-size:0;line-height:0">&nbsp;</td>' for k in line) + "</tr>" for line in order)
        return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'

    def points(b):
        items = b["items"]
        if tid in ("editorial", "steps"):
            out = []
            for n, it in enumerate(items, 1):
                below = 24 if n < len(items) else 0
                if tid == "steps":
                    mark = (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="40" height="40" align="center" bgcolor="{p["accent"]}" '
                            f'style="background-color:{p["accent"]};border-radius:20px;color:{on(p["accent"], "#ffffff")};font-family:{font};font-size:18px;line-height:40px;font-weight:bold">{n}</td></tr></table>')
                    size = ""
                else:
                    mark, size = str(n), f"font-family:{font};font-size:44px;line-height:1;font-style:italic;color:{p['link']};"
                out.append(f'<tr><td width="64" valign="top" align="{start}" style="{size}padding-bottom:{below}px">{mark}</td>'
                           f'<td valign="top" align="{start}" style="padding-bottom:{below}px;font-family:{font};font-size:16px;line-height:1.55;color:{ink}">'
                           f'<b style="font-size:18px;color:{head}">{ctx.fields(esc(it.get("title")))}</b><br>{words(it.get("text"))}</td></tr>')
            return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{"".join(out)}</table>'
        count = len(items) if len(items) <= 3 else 2
        each = inner // count
        bar = p["pop"] if dark else p["accent"]
        out = []
        for n, it in enumerate(items):
            if tid == "bold":
                top = f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="{p["deep"]}" style="background-color:{p["deep"]};height:4px;font-size:0;line-height:0">&nbsp;</td></tr></table>'
            else:
                middle = ' align="center"' if center else ""
                top = f'<table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"{middle}><tr><td height="4" bgcolor="{bar}" style="background-color:{bar};height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table>'
            new_row = "</tr><tr>" if n and n % count == 0 else ""
            out.append(f'<!--[if mso]>{new_row}<td valign="top" width="{each}"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:{each - 4}px">'
                       f'<div style="padding:0 {0 if center or rtl else 16}px 18px {16 if rtl and not center else 0}px;font-family:{font};font-size:15px;line-height:1.5;color:{ink};text-align:{align_word}">{top}'
                       f'<div style="padding-top:10px{";padding-left:8px;padding-right:8px" if center else ""}"><b style="color:{head}">{ctx.fields(esc(it.get("title")))}</b><br>{words(it.get("text"))}</div></div></div><!--[if mso]></td><![endif]-->')
        return ('<!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->' + "".join(out) + "<!--[if mso]></tr></table><![endif]-->")

    def masthead():
        if tid in ("spotlight", "night", "cards", "classic"):
            ground, color = p["deep"], "#ffffff"
        elif tid == "bold":
            ground, color = p["pop"], hero_ink
        else:
            ground, color = "#ffffff", p["deep"]
        name = text_of(b.get("text") or brand.get("name"))
        light = contrast(ground, "#ffffff") > 3
        logo = (brand.get("logo_on_dark_url") if light else None) or brand.get("logo_url")
        # a logo made for white paper gets a white plate on a dark ground
        plate = light and logo and not brand.get("logo_on_dark_url")
        if logo:
            picture_note(ctx, "The logo", logo)
            size = brand.get("logo_width") or 120
            mark = f'<img src="{esc(logo)}" width="{size}" alt="{esc(name)}" style="display:inline-block;width:{size}px;max-width:100%;height:auto;border:0;vertical-align:middle{";background-color:#ffffff;padding:8px 12px;border-radius:6px" if plate else ""}">'
        else:
            mark = esc(name)
        big = "font-size:24px;font-weight:normal" if tid == "editorial" else "font-size:19px;font-weight:bold"
        round_ = "border-radius:14px;" if tid == "cards" else ""
        return row(mark, ground, f"padding:26px {pad}px {22 if center or tid == 'cards' else 18}px;color:{color};{big};line-height:1.3;{round_}")

    def line(height, color):
        return (f'<tr><td style="padding:0 {pad}px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="{height}" bgcolor="{color}" '
                f'style="background-color:{color};height:{height}px;font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>')

    def stripe():
        cells = "".join(f'<td width="5%" height="8" bgcolor="{c}" style="background-color:{c};height:8px;font-size:0;line-height:0">&nbsp;</td>' for c in [p["accent"], "#ffffff", p["deep"], "#ffffff"] * 5)
        return f'<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table></td></tr>'

    def under_masthead():
        """What a template draws between the name at the top and the first part."""
        if tid == "steps":
            return line(4, p["pop"]) + gap(26, sheet)
        if tid == "classic":
            return gap(28, sheet)
        if tid == "editorial":
            return line(1, "#d5dadd") + gap(28, sheet)
        when = first_date(email) if tid == "invite" else None
        if not when:
            return ""
        ctx.note(f"On the Invitation design, the ticket at the top shows {when[0]} {when[1]}.")
        return row(f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="{p["accent"]}" style="background-color:{p["accent"]};padding:6px 28px;'
                   f'border-radius:8px 8px 0 0;color:{on(p["accent"], "#ffffff")};font-family:{font};font-size:15px;font-weight:bold">{when[0]}</td></tr><tr><td align="center" bgcolor="{p["bg"]}" '
                   f'style="background-color:{p["bg"]};padding:6px 28px 10px;border-radius:0 0 8px 8px;color:{on(p["bg"], p["deep"])};font-family:{font};font-size:44px;line-height:1.1;font-weight:bold">{when[1]}</td></tr></table>', sheet, "padding:0 0 24px")

    def footer():
        ground = p["deep"] if dark else p["bg"]
        color = mute if dark else on(ground, "#4d5c64", "#24313a")
        about = brand.get("footer") or {}
        address = b.get("address") or about.get("address")
        reason = b.get("reason") or about.get("reason")
        if ctx.provider == "hubspot":
            address = address or "Your address from HubSpot" if ctx.preview else HUBSPOT_ADDRESS
            ctx.note("HubSpot puts the postal address from your HubSpot settings in the footer, because its own templates must use it.")
        if not address:
            ctx.note("The footer has no postal address. Marketing email in the US and many other places must show one.")
        lines = [x if x == HUBSPOT_ADDRESS else words(x, color) for x in (address, reason) if x]
        ways = [f'<a href="{ctx.link("unsubscribe")}" style="color:{color};text-decoration:underline">{esc(labels["unsubscribe"])}</a>']
        if ctx.tags["preferences"]:
            ways.append(f'<a href="{ctx.link("preferences")}" style="color:{color};text-decoration:underline">{esc(labels["settings"])}</a>')
        lines.append(" &middot; ".join(ways))
        return (gap(12) if tid == "cards" else "") + row("<br>".join(lines), ground, f"padding:24px {pad}px;font-size:13px;line-height:1.6;color:{color};")

    rows = [stripe()] if tid == "letter" else []
    if blocks[0]["type"] != "brand":
        rows += ([] if tid == "cards" else [gap(36, hero_bg if hero_end else sheet)]) + [under_masthead()]
    for i, b in enumerate(blocks):
        kind = b["type"]
        if kind == "brand":
            rows.append(masthead())
            if i == 0:
                rows.append(under_masthead())
        elif kind == "heading":
            size = 24 if b.get("size") == "small" else t["size"]
            color = hero_ink if i < hero_end else head
            rows.append(cell(i, f'<h1 class="h{"s" if size == 24 else "l"}" style="margin:0;font-family:{font};font-size:{size}px;line-height:1.14;font-weight:{t["weight"]};color:{color}">{words(b.get("text"), color)}</h1>'))
        elif kind in ("text", "signature"):
            rows.append(cell(i, words(b.get("text"))))
        elif kind in ("image", "video"):
            href = ctx.url(b.get("href"))
            if b.get("href") and not href:
                ctx.note(f"The {kind} has a link that does not work: {text_of(b['href'])[:60]}")
            if kind == "video" and not href:
                ctx.note("The video has no page to open. Give it an https link to where the video plays.")
                href = "#"
            if not b.get("src"):
                ctx.note(f"The {kind} has no picture yet, so a strip of your colors stands in. Give it an https link to a hosted JPG, PNG or GIF.")
            else:
                picture_note(ctx, f"The {kind}'s picture", b["src"])
            if not str(b.get("alt") or "").strip():
                ctx.note(f"The {kind} has no description (alt). People who block pictures or use a screen reader will miss it.")
            rows.append(picture(b, i, href))
        elif kind == "button":
            href = ctx.url(b.get("href"))
            if not b.get("label"):
                ctx.note('A button has no words, so it says "Read more".')
            if not href:
                ctx.note(f'The button "{b.get("label") or ""}" has no working link yet.')
                href = "#"
            rows.append(cell(i, button(b.get("label") or "Read more", href)))
        elif kind == "points":
            rows.append(cell(i, points(b)))
        elif kind == "quote":
            by = f'<br><b style="font-size:14px">{ctx.fields(esc(b.get("by")))}</b>' if b.get("by") else ""
            rows.append(cell(i, f'<i style="font-size:21px;line-height:1.45;color:{head}">{words(b.get("text"))}</i>{by}'))
        elif kind == "divider":
            line = "#6b6178" if dark else "#d5dee2"
            rows.append(cell(i, f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="1" bgcolor="{line}" style="background-color:{line};height:1px;font-size:0;line-height:0">&nbsp;</td></tr></table>'))
        elif kind == "footer":
            rows.append(footer())

    outside = mix(p["deep"], "#000000", 0.45) if dark else p["bg"]
    body_bg = outside if tid == "cards" else sheet
    frame = f"border:10px solid {p['deep']};" if tid == "invite" else (f"border-top:6px solid {p['deep']};" if tid == "editorial" else "")
    # Outlook on Windows reads neither max-width nor a percentage as meant, so it gets a table of fixed width around this one
    fixed = f'<!--[if mso]><table role="presentation" align="center" width="{width}" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->'
    sheet_html = (fixed + f'<table role="presentation" align="center" width="{width}"{" dir=" + chr(34) + "rtl" + chr(34) if rtl else ""} cellpadding="0" cellspacing="0" border="0" bgcolor="{body_bg}" '
                  f'style="width:100%;max-width:{width}px;background-color:{body_bg};{frame}">\n' + "\n".join(rows) + "\n</table><!--[if mso]></td></tr></table><![endif]-->")
    inside = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{outside}" style="background-color:{outside}">'
              f'<tr><td align="center" style="padding:24px 8px">\n{sheet_html}\n</td></tr></table>')
    pre = ctx.fields(esc(plain(email.get("preheader"))))
    hidden = (f'<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{outside}">{pre}' + "&#847;&zwnj;&nbsp;" * 60 + "</div>") if pre else ""
    phone = min(34, t["size"])
    full = f"""<!doctype html>
<html lang="{esc(language)}"{' dir="rtl"' if rtl else ''} xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<title>{esc(FIELD.sub(lambda m: FALLBACK.get(m.group(1), ''), plain(email.get('subject'))))}</title>
<style>
table{{border-collapse:separate}}
@media(max-width:480px){{.col{{max-width:100%!important}}.hl{{font-size:{phone}px!important}}}}
</style>
</head>
<body style="margin:0;padding:0;background-color:{outside}">
<!-- Made with Sendoff, template: {t['name']} -->
{hidden}
{inside}
</body>
</html>
"""
    return full, inside


# ---------------------------------------------------------------- the page with all ten looks

def gallery(email, brand, provider="generic"):
    ctx = Context(provider, preview=True)
    order = rank(email)
    cards, sheets = [], []
    for n, t in enumerate(order, 1):
        _, inside = render(email, brand, t, ctx)
        tag = '<span class="so-best">Best fit</span>' if n == 1 else ""
        cards.append(f'<li><a class="so-card" href="#so-{t["id"]}" aria-label="See {t["name"]} in full"><span class="so-crop"><span class="so-mail" aria-hidden="true">{shrink(inside)}</span></span>'
                     f'<span class="so-meta"><b>{n}. {t["name"]}</b>{tag}<span>{t["desc"]}</span></span></a></li>')
        sheets.append(f'<section class="so-full" id="so-{t["id"]}"><header><b>{n}. {t["name"]}</b><a href="#so-top">Back to all ten</a></header><div>{inside}</div></section>')
    subject, pre = (FIELD.sub(lambda m: m.group(2) or FALLBACK.get(m.group(1), ""), esc(plain(email.get(k)))) for k in ("subject", "preheader"))
    top = next((b.get("text") for b in email["blocks"] if b["type"] == "brand"), None)
    sender = esc(brand.get("from_name") or brand.get("name") or top or "Your name")
    page = (Path(__file__).resolve().parent.parent / "assets" / "gallery.html").read_text(encoding="utf-8")
    for key, value in {"SENDER": sender, "INITIAL": sender[:1].upper(), "SUBJECT": subject or "No subject yet", "PREHEADER": pre, "CARDS": "\n".join(cards), "SHEETS": "\n".join(sheets)}.items():
        page = page.replace("<!--" + key + "-->", value)
    return page, ctx.notes


def shrink(inside):
    """Links inside a card would nest in the card's own link, so they become plain text there."""
    return re.sub(r"<(/?)a\b", r"<\1span", re.sub(r'\shref="[^"]*"', "", inside))


# ---------------------------------------------------------------- command line

def main():
    ap = argparse.ArgumentParser(description="Turn an email written as JSON into email-safe HTML.")
    ap.add_argument("what", choices=["gallery", "build", "templates"])
    ap.add_argument("email", nargs="?")
    ap.add_argument("--brand")
    ap.add_argument("--template")
    ap.add_argument("--provider", default="generic", choices=sorted(PROVIDERS))
    ap.add_argument("--out")
    ap.add_argument("--preview")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if a.what == "templates":
        print("\n".join(f"{t['id']:<10} {t['name']}: {t['desc']}" for t in TEMPLATES))
        return
    if not a.email:
        fail("Name the JSON file that holds the email.")
    brand = load_brand(a.brand)
    email = load(a.email, brand)
    if a.what == "gallery":
        page, notes = gallery(email, brand, a.provider)
        out = Path(a.out or "gallery.html")
        write(out, page)
        print(f"Wrote {out} with ten looks. Best fits: " + ", ".join(t["name"] for t in rank(email)[:3]) + ".")
    else:
        t = find_template(a.template or email.get("template") or rank(email)[0]["id"])
        ctx = Context(a.provider)
        full, _ = render(email, brand, t, ctx)
        out = Path(a.out or "email.html")
        write(out, full)
        notes = ctx.notes
        print(f"Wrote {out}: {t['name']}, for {ctx.name}, {len(full.encode("utf-8", "replace")) / 1024:.0f} KB.")
        if a.preview:
            write(a.preview, render(email, brand, t, Context(a.provider, preview=True))[0])
            print(f"Wrote {a.preview}, for looking at only. Names show as the word people see when theirs is missing.")
        for name, key in (("Subject", "subject"), ("Preview text", "preheader")):
            print(f"{name} to paste: " + (ctx.fields(plain(email.get(key)), plain=True) or "none yet"))
    for n in notes:
        print("Note: " + n)


if __name__ == "__main__":
    main()
