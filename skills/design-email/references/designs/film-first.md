# 2. Film first

Picture edge to edge, words centered.

- The picture comes before the headline. Without one, delete the VIDEO part and the rest closes up.
- For two or four points, copy or delete a line in the POINTS part and change `max-width:166px` to `252px` and `width="170"` to `256` in every one.
- Leave every other part as it is, or take the whole part out, from its comment to the next one.

| Color | In this look |
| - | - |
| Accent: buttons, links, small bars | `#2f6d4a` |
| Deep: headlines and dark grounds | `#173b28` |
| Page: the ground behind the email | `#eaf2ec` |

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
<body style="margin:0;padding:0;background-color:#eaf2ec">
<!-- Made with Sendoff, template: Film first -->
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#eaf2ec">[PREVIEW TEXT]&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#eaf2ec" style="background-color:#eaf2ec"><tr><td align="center" style="padding:24px 8px">
<!--[if mso]><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]--><table role="presentation" align="center" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%;max-width:600px;background-color:#ffffff;">
<!-- BRAND -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:26px 44px 22px;color:#173b28;font-size:19px;font-weight:bold;line-height:1.3;">[COMPANY]</td></tr>
<!-- VIDEO -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 0px 24px;color:#24313a;font-size:17px;line-height:1.6;"><a href="https://example.com/video" style="text-decoration:none"><img src="https://example.com/picture" width="600" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:0px"></a><p style="margin:0;padding:10px 44px 0;font-size:14px;line-height:1.5;color:#4d5c64"><a href="https://example.com/video" style="color:#4d5c64;font-weight:bold;text-decoration:underline">&#9654;&#xFE0E; Watch the video</a><br>[CAPTION]</p></td></tr>
<!-- HEADLINE -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;"><h1 class="hl" style="margin:0;font-family:Arial, Helvetica, sans-serif;font-size:36px;line-height:1.14;font-weight:bold;color:#173b28">[HEADLINE]</h1></td></tr>
<!-- TEXT -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;">Hi {{first_name}},<br><br>[TEXT with <a href="https://example.com/link" style="color:#2f6d4a;text-decoration:underline">a link</a>]</td></tr>
<!-- PICTURE -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 0px 24px;color:#24313a;font-size:17px;line-height:1.6;"><img src="https://example.com/second-picture" width="600" alt="[WHAT THE PICTURE SHOWS]" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:0px"><p style="margin:0;padding:10px 44px 0;font-size:14px;line-height:1.5;color:#4d5c64">[CAPTION]</p></td></tr>
<!-- POINTS -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 8px;color:#24313a;font-size:17px;line-height:1.6;"><!--[if mso]><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><![endif]-->
<!--[if mso]><td valign="top" width="170"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:166px"><div style="padding:0 0px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:center"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td height="4" bgcolor="#2f6d4a" style="background-color:#2f6d4a;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px;padding-left:8px;padding-right:8px"><b style="color:#173b28">[POINT 1]</b><br>[DETAIL 1]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="170"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:166px"><div style="padding:0 0px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:center"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td height="4" bgcolor="#2f6d4a" style="background-color:#2f6d4a;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px;padding-left:8px;padding-right:8px"><b style="color:#173b28">[POINT 2]</b><br>[DETAIL 2]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]><td valign="top" width="170"><![endif]--><div class="col" style="display:inline-block;vertical-align:top;width:100%;max-width:166px"><div style="padding:0 0px 18px 0px;font-family:Arial, Helvetica, sans-serif;font-size:15px;line-height:1.5;color:#24313a;text-align:center"><table role="presentation" width="36" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td height="4" bgcolor="#2f6d4a" style="background-color:#2f6d4a;height:4px;font-size:0;line-height:0;border-radius:2px">&nbsp;</td></tr></table><div style="padding-top:10px;padding-left:8px;padding-right:8px"><b style="color:#173b28">[POINT 3]</b><br>[DETAIL 3]</div></div></div><!--[if mso]></td><![endif]-->
<!--[if mso]></tr></table><![endif]--></td></tr>
<!-- QUOTE -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;"><i style="font-size:21px;line-height:1.45;color:#173b28">[QUOTE]</i><br><b style="font-size:14px">[NAME, ROLE]</b></td></tr>
<!-- BUTTON -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td bgcolor="#2f6d4a" align="center" style="background-color:#2f6d4a;border-radius:99px;mso-padding-alt:15px 30px"><a href="https://example.com/button" style="display:inline-block;padding:15px 30px;font-family:Arial, Helvetica, sans-serif;font-size:16px;line-height:1.3;font-weight:bold;color:#ffffff;text-decoration:none">[BUTTON]</a></td></tr></table></td></tr>
<!-- DIVIDER -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="1" bgcolor="#d5dee2" style="background-color:#d5dee2;height:1px;font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>
<!-- SIGNATURE -->
<tr><td align="center" bgcolor="#ffffff" style="background-color:#ffffff;font-family:Arial, Helvetica, sans-serif;padding:0px 44px 24px;color:#24313a;font-size:17px;line-height:1.6;">[SENDER]<br>[ROLE, COMPANY]</td></tr>
<!-- FOOTER -->
<tr><td align="center" bgcolor="#eaf2ec" style="background-color:#eaf2ec;font-family:Arial, Helvetica, sans-serif;padding:24px 44px;font-size:13px;line-height:1.6;color:#4d5c64;">[COMPANY, POSTAL ADDRESS]<br>[WHY THEY GET THIS EMAIL]<br><a href="{{unsubscribe_url}}" style="color:#4d5c64;text-decoration:underline">Unsubscribe</a> &middot; <a href="{{preferences_url}}" style="color:#4d5c64;text-decoration:underline">Email settings</a></td></tr>
</table><!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
```
