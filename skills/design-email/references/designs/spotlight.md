# 1. Spotlight

Dark opening, big headline.

- Without a VIDEO part, change the padding of the HEADLINE part to `14px 40px 36px`, and move the empty 30px row that ends the VIDEO part to the end of the HEADLINE part.
- For two or four points, copy or delete a line in the POINTS part and change `max-width:169px` to `256px` and `width="173"` to `260` in every one.
- Leave every other part as it is, or take the whole part out, from its comment to the next one.

| Color | In this look |
| - | - |
| Accent: buttons, links, small bars | `#0f6f8f` |
| Deep: headlines and dark grounds | `#0f3a4e` |
| Page: the ground behind the email | `#e6f1f3` |
| Bright: one highlight | `#ffc629` |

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
@media(max-width:480px){.col{max-width:100%!important}.hl{font-size:34px!important}}
</style>
</head>
<body style="margin:0;padding:0;background-color:#e6f1f3">
<!-- Made with Sendoff, template: Spotlight -->
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#e6f1f3">[PREVIEW TEXT]&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#e6f1f3" style="background-color:#e6f1f3"><tr><td align="center" style="padding:24px 8px">
<!--[if mso]><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]--><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%;max-width:600px;background-color:#ffffff;">
<!-- BRAND -->
<tr><td align="left" bgcolor="#0f3a4e" style="background-color:#0f3a4e;font-family:Arial, Helvetica, sans-serif;padding:26px 40px 18px;color:#ffffff;font-size:19px;font-weight:bold;line-height:1.3;">[COMPANY]</td></tr>
<!-- HEADLINE -->
<tr><td align="left" bgcolor="#0f3a4e" style="background-color:#0f3a4e;font-family:Arial, Helvetica, sans-serif;padding:14px 40px 24px;color:#ffffff;font-size:17px;line-height:1.6;"><h1 class="hl" style="margin:0;font-family:Arial, Helvetica, sans-serif;font-size:40px;line-height:1.14;font-weight:bold;color:#ffffff">[HEADLINE]</h1></td></tr>
<!-- VIDEO -->
<tr><td align="left" bgcolor="#0f3a4e" style="background-color:#0f3a4e;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 36px;color:#ffffff;font-size:17px;line-height:1.6;"><a href="https://example.com/video" style="text-decoration:none"><img src="https://example.com/picture.jpg" width="520" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:520px;height:auto;border:0;border-radius:10px"></a><p style="margin:0;padding:10px 0px 0;font-size:14px;line-height:1.5;color:#c9d3d8"><a href="https://example.com/video" style="color:#c9d3d8;font-weight:bold;text-decoration:underline">&#9654;&#xFE0E; Watch the video</a><br>[CAPTION]</p></td></tr><tr><td bgcolor="#ffffff" height="30" style="height:30px;line-height:30px;font-size:0">&nbsp;</td></tr>
<!-- TEXT -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;">Hi {{first_name}},<br><br>[TEXT with <a href="https://example.com/link" style="color:#0f6f8f;text-decoration:underline">a link</a>]</td></tr>
<!-- PICTURE -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;"><img src="https://example.com/second.jpg" width="520" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:520px;height:auto;border:0;border-radius:10px"><p style="margin:0;padding:10px 0px 0;font-size:14px;line-height:1.5;color:#4d5c64">[CAPTION]</p></td></tr>
<!-- POINTS -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 8px;color:#24313a;font-size:17px;line-height:1.6;"><!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->
<!--[if mso]><td valign="top" width="173"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:169px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#0f6f8f" style="background-color:#0f6f8f;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#0f3a4e">[POINT 1]</b><br>[DETAIL 1]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="173"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:169px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#0f6f8f" style="background-color:#0f6f8f;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#0f3a4e">[POINT 2]</b><br>[DETAIL 2]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="173"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:169px"><div style="padding:0 16px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:left"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0"><tr><td height="4" bgcolor="#0f6f8f" style="background-color:#0f6f8f;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px"><b style="color:#0f3a4e">[POINT 3]</b><br>[DETAIL 3]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]></tr></table><![endif]--></td></tr>
<!-- QUOTE -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;"><i style="font-size:21px;line-height:1.45;color:#0f3a4e">[QUOTE]</i><br><b style="font-size:14px">[NAME, ROLE]</b></td></tr>
<!-- BUTTON -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#ffc629" align="center" style="background-color:#ffc629;border-radius:99px;mso-padding-alt:15px 30px"><a href="https://example.com/button" style="display:inline-block;padding:15px 30px;font-family:Arial, Helvetica, sans-serif;font-size:16px;line-height:1.3;font-weight:bold;color:#0f3a4e;text-decoration:none">[BUTTON]</a></td></tr></table></td></tr>
<!-- DIVIDER -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="1" bgcolor="#d5dee2" style="background-color:#d5dee2;height:1px;font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>
<!-- SIGNATURE -->
<tr><td align="left" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 40px 24px;color:#24313a;font-size:17px;line-height:1.6;">[SENDER]<br>[ROLE, COMPANY]</td></tr>
<!-- FOOTER -->
<tr><td align="left" bgcolor="#e6f1f3" style="background-color:#e6f1f3;font-family:Arial, Helvetica, sans-serif;padding:24px 40px;font-size:13px;line-height:1.6;color:#4d5c64;">[COMPANY, POSTAL ADDRESS]<br>[WHY THEY GET THIS EMAIL]<br><a href="{{unsubscribe_url}}" style="color:#4d5c64;text-decoration:underline">Unsubscribe</a> &middot; <a href="{{preferences_url}}" style="color:#4d5c64;text-decoration:underline">Email settings</a></td></tr>
</table><!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
```
