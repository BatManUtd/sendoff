# A template that others can edit

Add these marks when people will change the words or pictures inside their email tool. Each name is used once, with letters, numbers and underscores only. Mark all that can change: the headline, the text, the date, the points, the cards, the pictures and the button. The unsubscribe link and the address stay as they are.

Say what you could not try: ask them to put it in as a test template and change one thing in each part before the team uses it. Here the `<title>` holds a name that does not go out of date, not the subject.

## Mailchimp

- Words: `mc:edit="headline"` on the `h1`, and the text in `<div mc:edit="text">`.
- Pictures: `mc:edit="picture"` on the `img`, and never inside another marked part.
- Button: `<div mc:edit="button">` around its table.
- Stories to add or take away: the template holds one story, and they add a copy for each further one. Put it in `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" mc:repeatable="story">`, with `mc:edit="story_picture"` on its picture and `<div mc:edit="story_words">` around its words and link. The table stands inside the cell of one part. In look 3 that cell is on PAGE without padding, and the table holds the GAP and the card. Give them this month's full email as a second file, without marks.
- Cards two in a row stay fixed in number, each with names of its own.
- Ask whether their Mailchimp plan takes coded templates.
- A part they can switch off: `mc:hideable` on its table or `div`, not on one that repeats.

## Klaviyo

- Each part they edit becomes a region. Its cell gets `data-klaviyo-region="true" data-klaviyo-region-width-pixels="INNER"`.
- Words inside it go in `<div class="klaviyo-block klaviyo-text-block">`, and a picture with its link in `<div class="klaviyo-block klaviyo-image-block">`.
- A card is not a cell, so put a table with one cell inside its `div`, and make that cell the region, PICWIDTH wide.
- A button's table goes in a text block, so that its words and link can change.
- They can add blocks of their own to a region, a product block too.

## Marketo

- Words: `<div class="mktoText" id="headline" mktoName="Headline">` around the `h1`, and the same around the text and the button, each with its own `id` and name. Capitals count.
- Pictures: `<div class="mktoImg" id="picture" mktoName="Picture">` around `<a><img></a>`, both tags inside even without a link. The `img` keeps its width, its description and its style. On the `div`, `mktoImgSrc` holds the picture's address and `mktoImgLink` its link.
- To add or take away whole parts, Marketo needs modules in one container. Offer that as a second step.

## HubSpot

This is a coded email template, made in the Design Manager. It needs Marketing Hub Professional or Enterprise.

- Headline: `{% text "headline" label="Headline", value="[HEADLINE]", no_wrapper=True %}` inside the `h1`. The button's words are done the same way, and so is its link, inside the quotes of the link.
- Text: `{% content_attribute "email_body" %}` before it and `{% end_content_attribute %}` after it. Only once in an email.
- Picture: `{% linked_image "picture" label="Picture", src="[PICTURE]", alt="[WHAT IT SHOWS]", width="INNER", style="max-width:100%;height:auto", link="[LINK]" %}` in place of the `img` and its link.
- Preview text: keep the hidden line, as `<div id="preview_text" style="display:none">` with `{% text "preview_text" label="Preview text", value="", no_wrapper=True %}` inside.
- The address and unsubscribe tags in the `tags` file are required.

## SendGrid, Brevo and others

There are no such marks here for these tools. Say so, give them the HTML for the tool's code editor, and point out which words and links to change. Never make up a mark.
