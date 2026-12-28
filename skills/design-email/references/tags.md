# Tags for each email tool

Copy a tag exactly and never guess one, because a wrong tag reaches readers as code. "there" is the word for a missing name.

- **Klaviyo:** first name `{{ first_name|default:'there' }}`, last name `{{ last_name|default:'' }}`, UNSUBSCRIBE `{% unsubscribe_link %}`, PREFERENCES `{% manage_preferences_link %}`.
- **Mailchimp:** first name `*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*`, last name `*|LNAME|*`, UNSUBSCRIBE `*|UNSUB|*`, PREFERENCES `*|UPDATE_PROFILE|*`. It also wants the audience's address in the footer: `*|LIST:ADDRESSLINE|*`, in place of the address line.
- **HubSpot:** first name `{{ contact.firstname }}`, last name `{{ contact.lastname }}`, UNSUBSCRIBE `{{ unsubscribe_link }}`, no PREFERENCES. The address line has to be `{{ site_settings.company_name }}, {{ site_settings.company_street_address_1 }}, {{ site_settings.company_city }}, {{ site_settings.company_state }}`. The word for a missing name is set in HubSpot.
- **SendGrid**, Marketing Campaigns only: first name `{{insert first_name 'default=there'}}`, last name `{{insert last_name 'default='}}`, UNSUBSCRIBE `{{{unsubscribe}}}`, PREFERENCES `{{{unsubscribe_preferences}}}`.
- **Brevo:** first name `{{ contact.FIRSTNAME }}`, last name `{{ contact.LASTNAME }}`, UNSUBSCRIBE `{{ unsubscribe }}`, PREFERENCES `{{ update_profile }}`. The word for a missing name is set in Brevo.
- **Marketo:** first name `{{lead.First Name:default=there}}`, last name `{{lead.Last Name}}`, UNSUBSCRIBE `{{system.unsubscribeLink}}`, no PREFERENCES.
- **Another tool, or none named:** leave `{{first_name}}`, `{{unsubscribe_url}}` and `{{preferences_url}}`, and list them for the person to swap.

With no PREFERENCES tag, take that link and the dot before it out. For the reader's company or another field, ask what the field is called in their tool.

The HTML goes wherever the tool takes custom HTML for a new template or campaign. Most tools ask for the subject and preview text on their own, so give those separately.
