# Sendoff: Email Design

Say what your email is about, and see it in ten designs side by side with your own words already in them. Pick one, and get HTML that is ready to paste into your email tool.

![Ten email designs side by side, each holding the same words](assets/gallery.webp)

## What it does

- **Design an email.** Claude writes it from your request and shows it in ten designs: Spotlight, Film first, Cards, Editorial, Big statement, Invitation, Step by step, Night, Letter and Clean banner. The best fit comes first.
- **Fit your email tool.** The HTML carries the right tags for names and unsubscribe links in Klaviyo, Mailchimp, HubSpot, SendGrid, Brevo and Marketo. Any other tool works with a plain version.
- **Put a video in an email.** Inboxes do not play video, so the email shows a picture that opens the page where your video plays.
- **Stay on brand.** Keep your colors, logo, footer, tone and words to avoid in one file that every design follows. One color is enough to start.
- **Check before you send.** Find missing unsubscribe links, dead links, unfinished text, wrong merge tags, dates on the wrong weekday, faint text and more, in any HTML email.

## Try it

- "Write a launch email for our new app. We have a video, and it's for people on the waiting list. Show me the designs."
- "Invite our customers to a webinar on Thursday, January 14 at 2 PM. We use Mailchimp."
- "Set up our email brand from this logo and these three old emails."
- "Check this newsletter before I send it."

## What it doesn't do

Sendoff designs and checks emails. It does not send them, hold contact lists or measure opens and clicks. Your email tool does that. No design looks the same in every inbox, so send yourself a test first.

## What it runs and what happens to your data

The plugin has three skills and two Python scripts, `build.py` and `check.py`. They use only Python's standard library (3.8 or newer). Claude runs them on the email in your working folder, and they write HTML files there. The scripts make no network requests, install nothing, and collect nothing. There is no account, no server and no tracking.

Pictures and logos in an email load from the links that you give, as in any email.

## Early version

This is version 0.1.0, built in the open. Tell me what you'd change and which email tool is missing by opening an issue in this repository.

## License

MIT
