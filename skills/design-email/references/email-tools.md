# Email tools

Every design uses five plain fields. Swap each for the person's email tool's own tag before you hand over the HTML, in the subject and preview text too.

In these tags, "there" is the word shown when the first name is missing.

### Klaviyo

- `{{first_name}}`: `{{ first_name|default:'there' }}`
- `{{last_name}}`: `{{ last_name|default:'' }}`
- `{{company}}`: no standard tag
- `{{unsubscribe_url}}`: `{% unsubscribe_link %}`
- `{{preferences_url}}`: `{% manage_preferences_link %}`

### Mailchimp

- `{{first_name}}`: `*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*`
- `{{last_name}}`: `*|LNAME|*`
- `{{company}}`: no standard tag
- `{{unsubscribe_url}}`: `*|UNSUB|*`
- `{{preferences_url}}`: `*|UPDATE_PROFILE|*`

### HubSpot

- `{{first_name}}`: `{{ contact.firstname }}`
- `{{last_name}}`: `{{ contact.lastname }}`
- `{{company}}`: `{{ contact.company }}`
- `{{unsubscribe_url}}`: `{{ unsubscribe_link }}`
- `{{preferences_url}}`: none, so take the "Email settings" link out

### SendGrid

- `{{first_name}}`: `{{insert first_name 'default=there'}}`
- `{{last_name}}`: `{{insert last_name 'default='}}`
- `{{company}}`: no standard tag
- `{{unsubscribe_url}}`: `{{{unsubscribe}}}`
- `{{preferences_url}}`: `{{{unsubscribe_preferences}}}`

### Brevo

- `{{first_name}}`: `{{ contact.FIRSTNAME }}`
- `{{last_name}}`: `{{ contact.LASTNAME }}`
- `{{company}}`: no standard tag
- `{{unsubscribe_url}}`: `{{ unsubscribe }}`
- `{{preferences_url}}`: `{{ update_profile }}`

### Marketo

- `{{first_name}}`: `{{lead.First Name:default=there}}`
- `{{last_name}}`: `{{lead.Last Name}}`
- `{{company}}`: `{{Company.Company Name}}`
- `{{unsubscribe_url}}`: `{{system.unsubscribeLink}}`
- `{{preferences_url}}`: none, so take the "Email settings" link out

Copy a tag exactly, with its spaces and signs. Never guess one. A wrong tag reaches readers as code, and a wrong unsubscribe tag leaves them no way out. Where it says "no standard tag", ask for the name of the person's own field, or write the sentence without it.

## Where the HTML goes, and what to tell the person

Menus move, so if a step is not there, look for a way to paste custom HTML.

- **Klaviyo:** a new template or campaign, HTML editor.
- **Mailchimp:** a new template, code your own, paste in code. Mailchimp also wants the audience's own address in the footer. `*|LIST:ADDRESSLINE|*` prints it, in place of the whole address line.
- **HubSpot:** design tools, a new HTML file for email. HubSpot refuses a coded template without the address from its own settings, so use this in the footer: `{{ site_settings.company_name }}, {{ site_settings.company_street_address_1 }}, {{ site_settings.company_city }}, {{ site_settings.company_state }} {{ site_settings.company_zip }}, {{ site_settings.company_country }}`. The word for a missing name is set in HubSpot.
- **SendGrid:** a new marketing design, code editor. These unsubscribe tags are for Marketing Campaigns, not for the email API.
- **Brevo:** a new template, paste your code. The word for a missing name is set in Brevo.
- **Marketo:** a new email template, HTML.
- **Another tool:** leave the five plain fields in, and list them for the person to swap for the tool's own tags. If they tell you the tags, swap them all.

Most tools ask for the subject and preview text in their own fields, so give those to the person on their own lines.
