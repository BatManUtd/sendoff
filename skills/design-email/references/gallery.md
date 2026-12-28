# The gallery page

One page that sketches the person's words in all ten looks, for choosing only. The email itself has more parts. Fill it in and save it as `gallery.html`:

1. Put the words at the top, once. Write `\"` for a double quote inside them. The month and day are the event's date. Without an event, leave both empty.
2. Repeat the `section` for each look, with class `l1` to `l10`, its name, and its four colors from the table in `looks.md` as `--a` accent, `--d` deep, `--p` page and `--b` bright. With a brand, use the brand's colors in all ten.
3. Give the best fit the class `best` too, so that it comes first.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ten looks, your words</title>
<style>
:root{--brand:"[COMPANY]";--head:"[HEADLINE]";--text:"[FIRST TWO SENTENCES]";--go:"[BUTTON]";--month:"[MONTH]";--day:"[DAY]"}
body{margin:0;background:#f5f1f4;color:#2b1524;font:15px/1.5 system-ui,sans-serif}
main{max-width:1500px;margin:auto;padding:40px 28px 60px;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:34px 24px}
header{grid-column:1/-1;order:-2}h1{font-size:32px;line-height:1.2;margin:0}header p{margin:6px 0 0;color:#66525f}
h2{font-size:16px;margin:12px 0 0}
.best{order:-1}.best h2::after{content:"Best fit";float:right;font-size:13px;color:#b3341a}
.m{--g:#fff;--i:#24313a;--t:var(--d);--c:var(--a);--k:#fff;--s:20px;height:440px;overflow:hidden;box-sizing:border-box;padding:14px 10px;border-radius:14px;outline:1px solid #dccfd8;background:var(--p);font:11px/1.55 var(--f,Arial,sans-serif);text-align:var(--l,left)}
.e{display:flex;flex-direction:column;min-height:100%;background:var(--g);color:var(--i)}
.e>*{padding:0 18px 14px}
.n{padding-top:14px;font-weight:700}.n::before{content:var(--brand);color:var(--t)}
.h{font-size:var(--s);line-height:1.15;font-weight:var(--w,700);color:var(--t)}.h::before{content:var(--head)}
.v::before{content:"\25B6";display:grid;place-items:center;height:88px;border-radius:var(--q,6px);color:#fff;font-size:18px;background:radial-gradient(circle at 80% 10%,var(--b),transparent 55%),linear-gradient(135deg,var(--a),var(--d));outline:1px solid #ffffff22}
.t::before{content:var(--text)}
.g::before{content:var(--go);display:inline-block;padding:7px 14px;border-radius:var(--r,4px);background:var(--c);color:var(--k);font-weight:700;border:var(--o,0)}
.x{display:none}
.l1 .m{--c:var(--b);--k:var(--d);--r:30px}.l1 :is(.n,.h,.v){background:var(--d);--t:#fff}.l1 .t{padding-top:14px}
.l2 .m{--l:center;--r:30px;--q:0;--s:18px}.l2 .n{order:-2}.l2 .v{order:-1;padding:0 0 14px}
.l3 .m{--g:none;--s:16px;--r:6px}.l3 .e>*{background:#fff;border-radius:8px;padding:12px;margin-bottom:7px}.l3 .n{background:var(--d)!important;--t:#fff}
.l4 .m{--l:center;--f:Georgia,serif;--w:400;--c:none;--k:var(--d);--o:1px solid var(--d);--q:0;--r:0}.l4 .e{border-top:4px solid var(--d)}.l4 .n{font-size:14px;font-weight:400}
.l5 .m{--c:var(--d);--r:0;--s:27px}.l5 :is(.n,.h){background:var(--b)}.l5 .h{margin-bottom:14px}
.l6 .m{--l:center;--f:Georgia,serif;--w:400;--s:18px}.l6 .e{border:5px solid var(--d);box-sizing:border-box}.l6 .x{display:block}.l6 .x::before{content:var(--month);display:block;width:54px;margin:auto;background:var(--a);color:#fff}.l6 .x::after{content:var(--day);display:block;width:54px;margin:auto;background:var(--p);color:var(--d);font:700 22px/1.4 Georgia,serif}
.l7 .m{--s:17px;--r:5px}.l7 .x{display:block;order:1}.l7 .x::before{content:"1\2003\2014\2014\A 2\2003\2014\2014\A 3\2003\2014\2014";white-space:pre;color:var(--a);font-weight:700}.l7 .v{display:none}.l7 .g{order:2}.l7 .n{border-bottom:3px solid var(--b);margin-bottom:14px}
.l8 .m{--g:var(--d);--i:#e9e6ee;--t:#fff;--c:var(--b);--k:var(--d);--r:30px}
.l9 .m{--f:Georgia,serif;--w:400;--s:15px;padding:14px 24px}.l9 .e{border-top:6px solid;border-image:repeating-linear-gradient(90deg,var(--a) 0 10px,var(--g) 10px 18px,var(--d) 18px 28px,var(--g) 28px 36px) 6}.l9 .v{display:none}
.l10 .m{--s:16px}.l10 .n{background:var(--d);--t:#fff;margin-bottom:14px}
</style>
</head>
<body>
<main>
<header><h1>Ten looks, your words</h1><p>Say which one you want, by name or number.</p></header>
<section class="l1 best" style="--a:#0f6f8f;--d:#0f3a4e;--p:#e6f1f3;--b:#ffc629"><div class="m"><div class="e"><div class="n"></div><div class="x"></div><div class="h"></div><div class="v"></div><div class="t"></div><div class="g"></div></div></div><h2>1. Spotlight</h2></section>
</main>
</body>
</html>
```

In look 7, the numbers in `.l7 .x::before` go up to the number of points. For an email with no picture, add `.v{display:none}.m{height:330px}` at the end of the style. For Arabic, Hebrew, Persian or Urdu, set `lang` and `dir="rtl"` on the first line.
