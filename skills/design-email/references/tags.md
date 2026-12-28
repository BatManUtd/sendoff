# Tags for each email tool

Copy a tag exactly and never guess one, because a wrong tag reaches readers as code. "there" is the word for a missing name. Where a tag is spelled out here, "dot" is a full stop with no space around it.

- **Klaviyo:** first name `{{ first_name|default:'there' }}`, last name `{{ last_name|default:'' }}`, UNSUBSCRIBE `{% unsubscribe_link %}`, PREFERENCES `{% manage_preferences_link %}`.
- **Mailchimp:** first name `*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*`, last name `*|LNAME|*`, UNSUBSCRIBE `*|UNSUB|*`, PREFERENCES `*|UPDATE_PROFILE|*`. It also wants the audience's address in the footer: `*|LIST:ADDRESSLINE|*`, in place of the address line.
- **HubSpot:** names go in two curly brackets on each side: "contact dot firstname" and "contact dot lastname". UNSUBSCRIBE `{{ unsubscribe_link }}`, no PREFERENCES. The address line has to use HubSpot's own tags, each in two curly brackets: "site_settings dot company_name", and in the same way company_street_address_1, company_city and company_state. The word for a missing name is chosen in HubSpot.
- **SendGrid**, Marketing Campaigns only: first name `{{insert first_name 'default=there'}}`, last name `{{insert last_name 'default='}}`, UNSUBSCRIBE `{{{unsubscribe}}}`, PREFERENCES `{{{unsubscribe_preferences}}}`.
- **Brevo:** names go in two curly brackets on each side: "contact dot FIRSTNAME" and "contact dot LASTNAME". UNSUBSCRIBE `{{ unsubscribe }}`, PREFERENCES `{{ update_profile }}`. The word for a missing name is chosen in Brevo.
- **Marketo:** each goes in two curly brackets on each side: "lead dot First Name:default=there", "lead dot Last Name", and "system dot unsubscribeLink" for UNSUBSCRIBE. No PREFERENCES.
- **Another tool, or none named:** leave `{{first_name}}`, `{{unsubscribe_url}}` and `{{preferences_url}}`, and list them for the person to swap.

With no PREFERENCES tag, take that link and the dot before it out. For the reader's company or another field, ask what the field is called in their tool.

The HTML goes wherever the tool takes custom HTML for a new template or campaign. Most tools ask for the subject and preview text on their own, so give those separately.
