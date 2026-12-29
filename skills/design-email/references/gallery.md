# The gallery page

One page that sketches the person's words in all ten looks, for choosing only. The email itself has more parts. Fill it in and save it as an HTML page called gallery:

1. Put the words in the first five lines of the style, once. Use curly quotes inside them. The month and day are the one date that the email is about, and stay empty without one.
2. Repeat the `section` for each look, with class `l1` to `l10` and its name.
3. Give the best fit the class `best` too, so that it comes first.
4. With a brand, put its colors in place of each look's own four, which are in the table of the `looks` file. The page of look 8 is darker than DEEP. Then add this at the end of the style, with the values from "With a brand" there: `.m .g::before{background:ACCENT;color:ONACCENT;border:0}.l4 .e{border-color:ACCENT}.l5 .e .n,.l5 .e .h{background:ACCENT;color:ONACCENT}.l5 .g::before{background:DEEP;color:#fff}.l7 .v::before,.l6 .x::before{color:ONACCENT}`

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ten looks, your words</title>
<style>
.n::before{content:"[COMPANY]"}
.h::before{content:"[HEADLINE]"}
.t::before{content:"[FIRST TWO SENTENCES]"}
.g::before{content:"[BUTTON]"}
.x::before{content:"[MONTH]"}.x::after{content:"[DAY]"}
body{margin:0;background:#f5f1f4;color:#2b1524;font:15px/1.5 system-ui,sans-serif}
main{max-width:1500px;margin:auto;padding:40px 28px 60px;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:34px 24px}
header{grid-column:1/-1;order:-2}h1{font-size:32px;line-height:1.2;margin:0}header p{margin:6px 0 0;color:#66525f}
h2{font-size:16px;margin:12px 0 0}
.best{order:-1}.best h2::after{content:"Best fit";float:right;font-size:13px;color:#b3341a}
.m{height:440px;overflow:hidden;box-sizing:border-box;padding:14px 10px;border-radius:14px;outline:1px solid #dccfd8;font:11px/1.55 Arial,sans-serif;color:#24313a}
.e{display:flex;flex-direction:column;min-height:100%;box-sizing:border-box;background:#fff}
.e div{padding:0 18px 14px}
.e .n{padding-top:14px;font-weight:700}
.h{font-size:20px;line-height:1.15;font-weight:700}
.v::before{content:"▶";display:grid;place-items:center;height:88px;border-radius:6px;color:#fff;font-size:18px}
.g::before{display:inline-block;padding:7px 14px;border-radius:4px;color:#fff;font-weight:700}
.e .x{display:none}
.v{order:1}.g{order:2}
.l1 .m{background:#e6f1f3}.l1 .n,.l1 .h,.l1 .v{background:#0f3a4e;color:#fff}.l1 .v::before{background:linear-gradient(135deg,#0f6f8f,#ffc629)}.l1 .v{order:0}.l1 .t{padding-top:14px}.l1 .g::before{background:#ffc629;color:#0f3a4e;border-radius:30px}
.l2 .m{background:#eaf2ec;text-align:center}.l2 .n,.l2 .h{color:#173b28}.l2 .h{font-size:18px}.l2 .n{order:-2}.l2 .e .v{order:-1;padding:0 0 14px}.l2 .v::before{background:linear-gradient(135deg,#173b28,#cde87a);border-radius:0}.l2 .g::before{background:#2f6d4a;border-radius:30px}
.l3 .m{background:#efecf8}.l3 .e{background:none}.l3 .e div{background:#fff;border-radius:8px;padding:12px;margin-bottom:7px}.l3 .h{font-size:16px;color:#2c2159}.l3 .e .n{background:#2c2159;color:#fff}.l3 .v::before{background:linear-gradient(135deg,#5b47a5,#f4b6d2)}.l3 .g::before{background:#5b47a5}
.l4 .m{background:#efeff1;text-align:center;font-family:Georgia,serif}.l4 .e{border-top:4px solid #17171a}.l4 .n,.l4 .h{color:#17171a}.l4 .e .n{font-size:14px;font-weight:400}.l4 .h{font-weight:400}.l4 .v::before{background:linear-gradient(135deg,#17171a,#e2e2e6);border-radius:0}.l4 .g::before{color:#17171a;border:1px solid #17171a;border-radius:0}
.l5 .m{background:#e6f1f3}.l5 .n,.l5 .h{background:#ffc629;color:#0f3a4e}.l5 .h{font-size:27px;margin-bottom:14px}.l5 .v::before{background:linear-gradient(135deg,#0f3a4e,#0f6f8f)}.l5 .g::before{background:#0f3a4e;border-radius:0}
.l6 .m{background:#efecf8;text-align:center;font-family:Georgia,serif}.l6 .e{border:5px solid #2c2159}.l6 .n,.l6 .h{color:#2c2159}.l6 .h{font-size:18px;font-weight:400}.l6 .e .x{display:block}.l6 .x::before,.l6 .x::after{display:block;width:54px;margin:auto}.l6 .x::before{background:#5b47a5;color:#fff}.l6 .x::after{background:#efecf8;color:#2c2159;font:700 22px/1.4 Georgia,serif}.l6 .v::before{background:linear-gradient(135deg,#5b47a5,#f4b6d2)}.l6 .g::before{background:#5b47a5}
.l7 .m{background:#eaf2ec}.l7 .n,.l7 .h{color:#173b28}.l7 .h{font-size:17px}.l7 .n{border-bottom:3px solid #cde87a;margin-bottom:14px}.l7 .v::before{content:"1  2  3";white-space:pre;height:34px;font-weight:700;background:#2f6d4a}.l7 .g::before{background:#2f6d4a}
.l8 .m{background:#181231}.l8 .e{background:#2c2159;color:#e9e6ee}.l8 .n,.l8 .h{color:#fff}.l8 .v::before{background:linear-gradient(135deg,#5b47a5,#f4b6d2)}.l8 .g::before{background:#f4b6d2;color:#2c2159;border-radius:30px}
.l9 .m{background:#fbeee8;font-family:Georgia,serif;padding:14px 24px}.l9 .e{border-top:6px dashed #b83a1b}.l9 .n,.l9 .h{color:#4a1a10}.l9 .h{font-size:15px;font-weight:400}.l9 .v{display:none}.l9 .g::before{background:#b83a1b}
.l10 .m{background:#e6f1f3}.l10 .e .n{background:#0f3a4e;color:#fff;margin-bottom:14px}.l10 .h{font-size:16px;color:#0f3a4e}.l10 .v::before{background:linear-gradient(135deg,#0f3a4e,#0f6f8f)}.l10 .g::before{background:#0f6f8f}
</style>
</head>
<body>
<main>
<header><h1>Ten looks, your words</h1><p>Say which one you want, by name or number.</p></header>
<section class="l1 best"><div class="m"><div class="e"><div class="n"></div><div class="x"></div><div class="h"></div><div class="v"></div><div class="t"></div><div class="g"></div></div></div><h2>1. Spotlight</h2></section>
</main>
</body>
</html>
```

For an email with no picture, add `.v{display:none}.m{height:330px}` at the end of the style. For Arabic, Hebrew, Persian or Urdu, set `lang` and `dir="rtl"` on the `<html>` tag.
