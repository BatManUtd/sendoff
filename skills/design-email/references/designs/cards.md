# 3. Cards

Each part on its own card.

- HEADLINE and TEXT share one card, and so do BUTTON and SIGNATURE. Every other part is a card of its own and starts with a 12px gap row, which goes when the part goes. Without a signature, change the BUTTON part to `padding:28px 28px 28px` and `border-radius:14px`. Without a button, start the SIGNATURE part with a gap row and give it those two values. A second TEXT part gets the same.
- For two or four points, copy or delete a line in the POINTS part and change `max-width:177px` to `268px` and `width="181"` to `272` in every one.
- Leave every other part as it is, or take the whole part out, from its comment to the next one.

| Color | In this look |
| - | - |
| Accent: buttons, links, small bars | `#5b47a5` |
| Deep: headlines and dark grounds | `#2c2159` |
| Page: the ground behind the email | `#efecf8` |

```html
<!doctype html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<title>[SUBJECT]</title>
<style>
table{border-collapse:separate}
@media(max-width:480px){.col{max-width:100%!important}.hl{font-size:30px!important}}
</style>
</head>
<body style="margin:0;padding:0;background-color:#efecf8">
<!-- Made with Sendoff, template: Cards -->
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#efecf8">[PREVIEW TEXT]&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#efecf8" style="background-color:#efecf8"><tr><td align="center" style="padding:24px 8px">
<!--[if mso]><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]--><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="#efecf8" style="width:100%;max-width:600px;background-color:#efecf8;">
<!-- BRAND -->
<tr><td align="left" bgcolor="#2c2159" style="background-color:#2c2159;font-family:Arial, Helvetica, sans-serif;padding:26px 28px 22px;color:#ffffff;font-size:19px;font-weight:bold;line-height:1.3;border-radius:14px;">[COMPANY]</td></tr>
<!-- HEADLINE -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:28px 28px 20px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 0px 0px;"><h1 class="hl" style="margin:0;font-family:Arial, Helvetica, sans-serif;font-size:30px;line-height:1.14;font-weight:bold;color:#2c2159">[HEADLINE]</h1></td></tr>
<!-- TEXT -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 28px 28px;color:#24313a;font-size:17px;line-height:1.6;border-radius:0px 0px 14px 14px;">Hi {{first_name}},<br><br>[TEXT with <a href="https://example.com/link" style="color:#5b47a5;text-decoration:underline">a link</a>]</td></tr>
<!-- VIDEO -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:14px 14px 14px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 14px 14px;"><a href="https://example.com/video" style="text-decoration:none"><img src="https://example.com/picture.jpg" width="572" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:572px;height:auto;border:0;border-radius:10px"></a><p style="margin:0;padding:10px 14px 0;font-size:14px;line-height:1.5;color:#4d5c64"><a href="https://example.com/video" style="color:#4d5c64;font-weight:bold;text-decoration:underline">&#9654;&#xFE0E; Watch the video</a><br>[CAPTION]</p></td></tr>
<!-- PICTURE -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:14px 14px 14px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 14px 14px;"><img src="https://example.com/second.jpg" width="572" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:572px;height:auto;border:0;border-radius:10px"><p style="margin:0;padding:10px 14px 0;font-size:14px;line-height:1.5;color:#4d5c64">[CAPTION]</p></td></tr>
<!-- POINTS -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:28px 28px 14px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 14px 14px;"><!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->
<!--[if mso]><td valign="top" width="181"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:177px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#5b47a5" style="background-color:#5b47a5;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#2c2159">[POINT 1]</b><br>[DETAIL 1]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="181"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:177px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#5b47a5" style="background-color:#5b47a5;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#2c2159">[POINT 2]</b><br>[DETAIL 2]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="181"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:177px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#5b47a5" style="background-color:#5b47a5;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#2c2159">[POINT 3]</b><br>[DETAIL 3]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]></tr></table><![endif]--></td></tr>
<!-- QUOTE -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:28px 28px 28px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 14px 14px;"><i style="font-size:21px;line-height:1.45;color:#2c2159">[QUOTE]</i><br><b style="font-size:14px">[NAME, ROLE]</b></td></tr>
<!-- BUTTON -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:28px 28px 20px;color:#24313a;font-size:17px;line-height:1.6;border-radius:14px 14px 0px 0px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#5b47a5" align="center" style="background-color:#5b47a5;border-radius:10px;mso-padding-alt:15px 30px"><a href="https://example.com/button" style="display:inline-block;padding:15px 30px;font-family:Arial, Helvetica, sans-serif;font-size:16px;line-height:1.3;font-weight:bold;color:#ffffff;text-decoration:none">[BUTTON]</a></td></tr></table></td></tr>
<!-- SIGNATURE -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 28px 28px;color:#24313a;font-size:17px;line-height:1.6;border-radius:0px 0px 14px 14px;">[SENDER]<br>[ROLE, COMPANY]</td></tr>
<!-- FOOTER -->
<tr><td height="12" style="height:12px;line-height:12px;font-size:0">&nbsp;</td></tr><tr><td align="left" bgcolor="#efecf8" style="background-color:#efecf8;font-family:Arial, Helvetica, sans-serif;padding:24px 28px;font-size:13px;line-height:1.6;color:#4d5c64;">[COMPANY, POSTAL ADDRESS]<br>[WHY THEY GET THIS EMAIL]<br><a href="{{unsubscribe_url}}" style="color:#4d5c64;text-decoration:underline">Unsubscribe</a> &middot; <a href="{{preferences_url}}" style="color:#4d5c64;text-decoration:underline">Email settings</a></td></tr>
</table><!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
```
