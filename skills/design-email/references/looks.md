# The ten looks

Every look uses the parts further down with its own values. Words in capitals, such as DEEP, stand for a value.

| Look | ACCENT | DEEP | PAGE | BRIGHT | ALIGN | SIDE | HEAD | ROUND |
| - | - | - | - | - | - | - | - | - |
| 1. Spotlight | #0f6f8f | #0f3a4e | #e6f1f3 | #ffc629 | left | 40 | 40 | 99 |
| 2. Film first | #2f6d4a | #173b28 | #eaf2ec | #cde87a | center | 44 | 36 | 99 |
| 3. Cards | #5b47a5 | #2c2159 | #efecf8 | #f4b6d2 | left | 28 | 30 | 10 |
| 4. Editorial | #26262b | #17171a | #efeff1 | #e2e2e6 | center | 48 | 40 | 0 |
| 5. Big statement | #0f6f8f | #0f3a4e | #e6f1f3 | #ffc629 | left | 40 | 54 | 0 |
| 6. Invitation | #5b47a5 | #2c2159 | #efecf8 | #f4b6d2 | center | 44 | 36 | 4 |
| 7. Step by step | #2f6d4a | #173b28 | #eaf2ec | #cde87a | left | 44 | 32 | 8 |
| 8. Night | #5b47a5 | #2c2159 | #181231 | #f4b6d2 | left | 40 | 40 | 99 |
| 9. Letter | #b83a1b | #4a1a10 | #fbeee8 | #ffb199 | left | 48 | 24 | 4 |
| 10. Clean banner | #0f6f8f | #0f3a4e | #e6f1f3 | #ffc629 | left | 32 | 30 | 6 |

The other values, unless a look below changes them:

- GROUND, behind each part: `#ffffff`. INK, the words: `#24313a`. SOFT, small words: `#4d5c64`.
- TITLE, the headline and bold words: DEEP. BUTTON and BAR: ACCENT. ONACCENT, words on ACCENT: `#ffffff`. BUTTONINK: ONACCENT.
- FONT: `Arial,Helvetica,sans-serif`, and `Georgia,'Times New Roman',serif` in looks 4, 6 and 9, where the headline is `font-weight:normal`.
- On a table, write `align="ALIGN"` only in a centered look, and leave it out in the others.
- SPACE, in an empty cell: the HTML code for a space that does not break. Outlook drops a cell without it.
- WIDTH: 600, and 540 in look 9. INNER: WIDTH minus twice SIDE. COLUMN: INNER divided by the number of points, rounded down.

## With a brand

The brand's four colors take the place of the look's. From an accent alone, make DEEP a very dark shade of it, PAGE a very pale tint and BRIGHT a light tint. Look 8 needs PAGE darker than DEEP. If they only name a color, pick a code and say so. These rules win over the look's own, so that the main color is always seen:

- **BUTTON is ACCENT in every look**, with no border, and BAR too. In look 4 the top border is ACCENT. In look 5, BRAND and HEADLINE sit on ACCENT, with all their words in ONACCENT, and only there BUTTON is DEEP, with BUTTONINK `#ffffff`.
- **ONACCENT:** work out the contrast, never judge it by eye. White if it reaches 4.5 to 1 on ACCENT, else DEEP if that does, else `#111111`. White passes on `#0f6f8f` (5.7) and `#b5562f` (4.8). It fails on `#ff2d87` (3.5), `#ff6b00` (2.9) and `#1da1f2` (2.8).
- **Links** are ACCENT if that reaches 4.5 to 1 on GROUND, else DEEP and underlined.
- **Look 8:** links are BRIGHT. If ACCENT is under 3 to 1 on DEEP, BUTTON is BRIGHT with DEEP words.

## What makes each look its own

1. **Spotlight:** BRAND, HEADLINE and VIDEO come first, on DEEP, with INK and TITLE white and SOFT `#c9d3d8`. BUTTON is BRIGHT with DEEP words.
2. **Film first:** VIDEO comes before HEADLINE. Pictures run edge to edge: no side padding on that part, INNER is 600, square corners. The caption keeps the side padding.
3. **Cards:** PAGE shows between the parts. Each part has `border-radius:14px`, 28px of padding at the top and bottom, and a GAP of PAGE 12px high before it. BRAND is a card on DEEP with white words. TEXT joins the card of HEADLINE, and SIGNATURE the card of the button: no gap and no top padding there, square corners where the two meet. POINTS gets 10px at the bottom. The big table's own ground is PAGE too. This spacing replaces the usual padding and the 28px GAP.
4. **Editorial:** the big table has `border-top:6px solid DEEP`. BRAND is 24px and not bold, with a DIVIDER under it. BUTTON is white with DEEP words and `border:2px solid DEEP`. In POINTS, the number takes the place of the bar: `<div class="di" style="font-size:30px;line-height:1.2;color:TITLE">1</div>`.
5. **Big statement:** BRAND and HEADLINE sit on BRIGHT. BUTTON and BAR are DEEP, and the bar is as wide as its column.
6. **Invitation:** the big table has `border:10px solid DEEP`, so INNER is 20 less. DATE comes after BRAND.
7. **Step by step:** a GAP of BRIGHT 4px high under BRAND, then the usual 28px GAP. Use STEPS in place of POINTS.
8. **Night:** GROUND is DEEP everywhere, footer aside, INK `#e9e6ee`, TITLE white, SOFT `#c9d3d8`. Links in TEXT, BAR and BUTTON are BRIGHT, with DEEP words on the button. PAGE is darker than DEEP, with a brand too.
9. **Letter:** a STRIPE at the very top.
10. **Clean banner:** BRAND sits on DEEP with white words.

Where the ground changes from one part to the next, put a GAP of the new ground 28px high between them. The footer needs none.

## Dark mode

Apple Mail uses the dark colors in the page's style, and Outlook on the web and on phones the two lines for the button. Gmail and Outlook on Windows change colors on their own, and nobody can stop that. The classes do the work:

- `dg` on the cell of each part and GAP whose GROUND is white, `dp` on those on PAGE, and `dz` on the big table (`dp` in look 3).
- None on DEEP, BRIGHT or ACCENT, which stay as they are, and none on the thin line of a DIVIDER.
- `bt` and `bc` on every button.
- Look 8 is dark already: take out `dg`, `dp` and `dz` there, and keep the other two.
- Look 5: add `.dg .bc{background-color:BRIGHT!important}.dg .bt{color:DEEP!important}` to the dark line, or its button vanishes.

## The page

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>[SUBJECT]</title>
<style>
@media(max-width:480px){.col,.col .w{max-width:100%!important}.big{font-size:31px!important}}
@media(prefers-color-scheme:dark){.dp{background-color:#14171a!important;color:#b9c2c7!important}.dg,.dz{background-color:#20262a!important}.dg,.dg p,.di{color:#e4e8ea!important}.dg h1,.dg b,.dg i{color:#ffffff!important}.dg a,.dp a{color:BRIGHT!important}.dg .bt{color:BUTTONINK!important}}
[data-ogsc] .bt{color:BUTTONINK!important}
[data-ogsb] .bc{background-color:BUTTON!important}
</style>
</head>
<body class="dp" style="margin:0;padding:0;background-color:PAGE">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all">[PREVIEW TEXT]</div>
<table role="presentation" class="dp" width="100%" cellpadding="0" cellspacing="0" bgcolor="PAGE"><tr><td align="center" style="padding:24px 8px">
<!--[if mso]><table role="presentation" width="WIDTH" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" class="dz" width="100%" cellpadding="0" cellspacing="0" bgcolor="GROUND" style="max-width:WIDTHpx;background-color:GROUND">
PARTS
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
```

## The parts

Every part is one row. CONTENT is what the list under it gives:

```html
<tr><td class="dg" align="ALIGN" bgcolor="GROUND" style="background-color:GROUND;padding:0 SIDEpx 24px;font-family:FONT;font-size:17px;line-height:1.6;color:INK">CONTENT</td></tr>
```

**BRAND**, with `padding:26px SIDEpx 20px`:

```html
<b style="font-size:19px;color:TITLE">[COMPANY]</b>
```

**HEADLINE**. Leave the class out when HEAD is 32 or less:

```html
<h1 class="big" style="margin:0;font-family:FONT;font-size:HEADpx;line-height:1.14;color:TITLE">[HEADLINE]</h1>
```

**TEXT**: the words, with `<br><br>` between paragraphs. Links are in ACCENT.

**VIDEO**. Link both the picture and the words "▶ Watch the video" to the page where the video plays. That link is bold and in SOFT. For a plain picture, leave out the links and those words:

```html
<img src="[PICTURE]" width="INNER" alt="[WHAT IT SHOWS]" style="display:block;width:100%;max-width:INNERpx;height:auto;border:0;border-radius:10px">
<p style="margin:0;padding-top:10px;font-size:14px;line-height:1.5;color:SOFT">▶ Watch the video<br>[CAPTION]</p>
```

**POINTS**. The middle four lines are one point, so write them once for each. No line break or space between points:

```html
<!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->
<!--[if mso]><td valign="top" width="COLUMN"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:COLUMNpx"><div style="padding:0 14px 16px 0;font-size:15px;line-height:1.5">
<table role="presentation" width="36" align="ALIGN" cellpadding="0" cellspacing="0"><tr><td height="4" bgcolor="BAR" style="height:4px;font-size:0;line-height:0">SPACE</td></tr></table>
<div style="padding-top:10px"><b style="color:TITLE">[POINT]</b><br>[DETAIL]</div>
</div></div><!--[if mso]></td><![endif]-->
<!--[if mso]></tr></table><![endif]-->
```

In a centered look use `padding:0 7px 16px`.

**CARDS**, for products, stories, speakers or anything with its own picture. The lines between the first and last are one card. Leave out what it doesn't have, and put no line break or space between cards:

```html
<!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->
<!--[if mso]><td valign="top" width="COLUMN"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:COLUMNpx"><div style="padding:0 7px 24px;font-size:15px;line-height:1.5">
<img class="w" src="[PICTURE]" width="PICWIDTH" alt="[WHAT IT SHOWS]" style="display:block;width:100%;max-width:PICWIDTHpx;height:auto;border:0;border-radius:8px">
<div style="padding-top:12px"><b style="font-size:18px;color:TITLE">[TITLE]</b><br>[DETAIL]</div>
<div style="padding-top:6px;font-size:16px"><s>[OLD PRICE]</s> <b style="color:TITLE">[PRICE]</b></div>
<div style="padding-top:12px">[CARD LINK]</div>
</div></div><!--[if mso]></td><![endif]-->
<!--[if mso]></tr></table><![endif]-->
```

- **Two in a row**, for products and people: the part's side padding is SIDE minus 7, COLUMN is INNER plus 14, halved, and PICWIDTH is COLUMN minus 14. After every second card but the last, put `<!--[if mso]></tr><tr><![endif]-->`.
- **One in a row**, for stories: COLUMN and PICWIDTH are INNER, and the inner side padding is 0. In look 3, each story is a card of its own.
- **A small portrait:** PICWIDTH is 120, without the class `w`.
- The picture has the same link as the card. On a phone, cards stand one under the other.
- **[CARD LINK]** for a product is a BUTTON with `padding:10px 20px` in both places and `font-size:14px`. For a story it is a bold link such as "Read the story". Say in the words which product or story it opens.
- With a link on every card, the main BUTTON can go.

**STEPS**, one table row for each point:

```html
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td width="50" valign="top" style="padding-bottom:18px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="34" height="34" align="center" bgcolor="ACCENT" style="border-radius:17px;color:ONACCENT;font-family:FONT;font-size:16px;font-weight:bold">1</td></tr></table></td><td class="di" style="padding-bottom:18px;font-family:FONT;font-size:16px;line-height:1.5;color:INK"><b style="color:TITLE">[POINT]</b><br>[DETAIL]</td></tr></table>
```

**DATE**, with the day of the event:

```html
<table role="presentation" align="center" cellpadding="0" cellspacing="0" style="font-family:FONT;font-weight:bold"><tr><td align="center" bgcolor="ACCENT" style="padding:6px 28px;border-radius:8px 8px 0 0;color:ONACCENT;font-size:15px">[MONTH]</td></tr><tr><td align="center" bgcolor="PAGE" style="padding:4px 28px 8px;border-radius:0 0 8px 8px;color:DEEP;font-size:44px;line-height:1.1">[DAY]</td></tr></table>
```

**QUOTE**:

```html
<i style="font-size:21px;line-height:1.45;color:TITLE">[QUOTE]</i><br><b style="font-size:14px">[NAME, ROLE]</b>
```

**BUTTON**. The words are a link with `class="bt"` and the style `display:inline-block;padding:15px 30px;font-family:FONT;font-size:16px;line-height:1.3;font-weight:bold;color:BUTTONINK;text-decoration:none`:

```html
<table role="presentation" align="ALIGN" cellpadding="0" cellspacing="0"><tr><td class="bc" align="center" bgcolor="BUTTON" style="border-radius:ROUNDpx;mso-padding-alt:15px 30px">[BUTTON]</td></tr></table>
```

**SIGNATURE**: the sender's name, a line break, then role and company.

**FOOTER**, on PAGE, with `padding:24px SIDEpx`, `font-size:13px` and SOFT words and links, holds three lines: the company and postal address, why the reader gets this email, and the links "Unsubscribe · Email preferences". Those two go to the UNSUBSCRIBE and PREFERENCES tags of the email tool.

**DIVIDER** is a normal part that holds `<table role="presentation" width="100%" cellpadding="0" cellspacing="0">`, a GAP 1px high in `#d5dee2`, and `</table>`.

**GAP**, a row of its own:

```html
<tr><td class="dg" height="28" bgcolor="GROUND" style="height:28px;font-size:0;line-height:0">SPACE</td></tr>
```

**STRIPE**: one row that holds a table with 20 cells of 5% width, each like GAP and 8px high, in ACCENT, GROUND, DEEP, GROUND over and over.
