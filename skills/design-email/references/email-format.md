# The email file

One JSON object:

| Field | What it is |
| - | - |
| `about` | What the person asked for, in a few words, such as "product launch with a film". It decides which designs come first. |
| `subject`, `preheader` | The subject and the preview text. |
| `kind` | `"personal"` for a one-to-one email, which gets no footer. Leave it out for everything else. |
| `language` | Such as `en`, `fr` or `ta`. `en` when left out. Arabic, Hebrew, Persian and Urdu run right to left. |
| `labels` | The words that the script adds by itself, for a language other than English, German, French or Spanish: `{ "unsubscribe": "...", "settings": "...", "watch": "..." }`. |
| `template` | Optional. The design to build when none is named on the command line. |
| `blocks` | The parts of the email, in order. |

## Parts

| `type` | Fields | Notes |
| - | - | - |
| `brand` | `text` | The company's name at the top. Added by itself when a brand file has a name or logo, so put it in when there is no brand file. |
| `heading` | `text`, `size` | `size: "small"` for a second headline further down. |
| `text` | `text` | Simple formatting only: `<b> <i> <u> <br> <ul> <ol> <li> <a href>`. `\n\n` starts a new paragraph. |
| `image` | `src`, `alt`, `caption`, `href` | `src` is an https link to a JPG, PNG or GIF. `alt` says what is in the picture. |
| `video` | `src`, `alt`, `href`, `seconds`, `label`, `caption` | `src` is a still or a GIF, `href` is the page where the video plays. |
| `button` | `label`, `href` | One main button is best. |
| `points` | `items`: `[{ "title", "text" }]` | Two to four. Some designs show them as numbers, so keep an order that makes sense. |
| `quote` | `text`, `by` | Only words that someone really said. |
| `divider` | none | A thin line. |
| `signature` | `text` | Name, then role and company after `<br>`. |
| `footer` | `address`, `reason` | Postal address, and why the person gets this. The unsubscribe link is added by itself. Added by itself when left out. |

A part without a picture yet can leave `src` out. A strip in the email's colors stands in, and the script says so.

## Designs

| Name | Good for |
| - | - |
| Spotlight | A launch: dark opening, big headline, picture under it |
| Film first | A video or a strong picture, edge to edge |
| Cards | A newsletter or several updates, each on its own card |
| Editorial | Stories, in a magazine style with numbered points |
| Big statement | An offer, a deadline, one huge line |
| Invitation | An event. The first date with a weekday, or else the first date, shows as a ticket |
| Step by step | A welcome or a how-to. Needs `points` |
| Night | A film or a teaser, dark from top to bottom |
| Letter | A note from a person, a thank you, an apology |
| Clean banner | A notice, a policy, an invoice |

## Brand file

`sendoff-brand.json`, made by the `email-brand` skill. Every field is optional:

```json
{
  "name": "Kestrel",
  "from_name": "Maya at Kestrel",
  "logo_url": "https://example.com/logo.png",
  "logo_on_dark_url": "https://example.com/logo-white.png",
  "logo_width": 120,
  "colors": { "accent": "#0f6f8f", "deep": "#0f3a4e", "bg": "#e6f1f3", "pop": "#ffc629" },
  "font": "clean",
  "footer": { "address": "Kestrel, 14 Wharf Lane, Bristol", "reason": "You get this because you signed up for product news." }
}
```

`accent` alone is enough: the other three colors are worked out from it. `font` is `clean` (Arial), `classic` (Georgia) or `friendly` (Verdana), because those are the fonts that inboxes have. Colors that cannot be read are darkened.
