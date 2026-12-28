# Email tools

What `--provider` changes: the tags for names, for the unsubscribe link and for email settings. Menus move, so if a step below is not there, look for a way to paste custom HTML.

| Tool | Where the HTML goes | Good to know |
| - | - | - |
| Klaviyo | A new template or campaign, HTML editor | Names have a fallback word in the tag itself. |
| Mailchimp | A new template, code your own, paste in code | Names use an if and else tag, so nobody sees a gap. Mailchimp also wants the audience's own address. `*|LIST:ADDRESSLINE|*` prints it. |
| HubSpot | Design tools, a new HTML file for email | The footer uses the address in HubSpot's settings, because HubSpot refuses a coded template without it. Set the word for a missing name in HubSpot. |
| SendGrid | A new marketing design, code editor | The unsubscribe tags are for Marketing Campaigns. For the email API, use SendGrid's own group tags instead. |
| Brevo | A new template, paste your code | Set the word for a missing name in Brevo. |
| Marketo | A new email template, HTML | Names carry a default in the token itself. |

## Another tool

Build with `--provider generic`. It leaves these five, for the person to swap for their tool's own tags:

`{{first_name}}`, `{{last_name}}`, `{{company}}`, `{{unsubscribe_url}}`, `{{preferences_url}}`

If the person tells you the tool's tags, replace all five in `email.html` and check it again. Never guess a tag. A wrong one reaches readers as code, and a wrong unsubscribe tag leaves them no way out.

## Subject and preview text

Most tools ask for these in their own fields, not in the HTML, so give them to the person on their own lines. `build.py` prints both with the tool's own tags.
