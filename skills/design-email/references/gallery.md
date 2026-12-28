# The gallery page

One page with the person's email in all ten looks. It shows ten small pictures side by side, and the whole email in the look they press. It has no script. The page is for choosing only, and is never pasted into an email tool.

Copy the page below whole and change only these places:

1. The quoted words near the top, which fill the ten small pictures. Write `\"` for a double quote inside them. `--w-month` and `--w-day` are the event's date, or today's when there is none.
2. `--picture`: `url("https://...")` for a picture that the person gave. With `none`, a colored pattern stands in for a picture to come. For an email without a picture, set `--show-picture` to `none`. With a brand file, add `--accent`, `--deep`, `--page` and `--bright` here with the brand's colors.
3. `checked` goes on the input of the look that fits best, and `class="card best"` on its label. Take both off number 1 when it is another one.
4. The whole email near the end, written once: subject, preview text and each part. Greet with the word for a missing name, such as "Hi there". Delete the parts it does not have, such as `pic`, `pts` or `btn`. Put a quote in an extra `<i class="s text">` after the points.

For Arabic, Hebrew, Persian or Urdu, set `lang` and add `dir="rtl"` on the first line.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ten looks, your words</title>
<style>
/* 1. The short words in the ten small pictures. Escape a double quote as \" */
:root{
  --w-brand:"Kestrel";
  --w-head:"A road closes. Your route is already fixed.";
  --w-text:"Until now, a closed road meant a phone call to dispatch. Kestrel Routes spots the closure and sends the driver a new route.";
  --w-button:"See how it works";
  --w-month:"Jan";
  --w-day:"14";
  /* 2. The picture and the brand colors */
  --picture:none; --show-picture:block;
}
/* The looks. Nothing to change until step 3. */
*{box-sizing:border-box}
body{margin:0;background:#f5f1f4;color:#2b1524;font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:1680px;margin:auto;padding:40px 36px 60px}
h1{font-size:32px;line-height:1.15;margin:0 0 6px;letter-spacing:-.01em}
.lead{margin:0 0 28px;color:#66525f;max-width:60ch}
input.r{position:absolute;opacity:0;pointer-events:none}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,640px);gap:40px;align-items:start}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:26px 18px}
.card{display:block;cursor:pointer;font-size:14px;color:#66525f}
.card b{display:block;margin-top:10px;font-size:15px;color:#2b1524}
.card.best{order:-1}
.card.best b::after{content:"Best fit";float:inline-end;font-size:12px;line-height:22px;color:#b3341a}
.mini{display:block;height:226px;overflow:hidden;border-radius:12px;outline:1px solid #dccfd8;font-size:4.6px;transition:outline-color .15s,transform .15s}
.card:hover .mini{transform:translateY(-2px);outline-color:#8a6f82}
.inbox{background:#fff;border-radius:14px;outline:1px solid #dccfd8;padding:14px 18px;margin:0 0 16px;line-height:1.45}
.inbox span{color:#66525f;display:block}
.full{font-size:16px;border-radius:14px;overflow:hidden;outline:1px solid #dccfd8}
.side{position:sticky;top:20px}
/* the ten looks */
.d1,#r1:checked~.cols .full{--A:var(--accent,#0f6f8f);--D:var(--deep,#0f3a4e);--P:var(--page,#e6f1f3);--B:var(--bright,#ffc629);--hero:var(--D);--heroc:#fff;--headc:#fff;--picg:var(--D);--picc:#c9d3d8;--opic:3;--hs:2.45em;--btn:var(--B);--btnc:var(--D);--rad:9em;--tp:1.7em}
.d2,#r2:checked~.cols .full{--A:var(--accent,#2f6d4a);--D:var(--deep,#173b28);--P:var(--page,#eaf2ec);--B:var(--bright,#cde87a);--al:center;--opic:1;--picx:0;--picr:0;--hs:2.2em;--btn:var(--A);--rad:9em}
.d3,#r3:checked~.cols .full{--A:var(--accent,#5b47a5);--D:var(--deep,#2c2159);--P:var(--page,#efecf8);--B:var(--bright,#f4b6d2);--hero0:var(--D);--heroc:#fff;--hs:1.85em;--btn:var(--A);--rad:.6em;--gap:.75em;--card:.75em;--paper:transparent}
.d4,#r4:checked~.cols .full{--A:var(--accent,#26262b);--D:var(--deep,#17171a);--P:var(--page,#efeff1);--B:var(--bright,#e2e2e6);--al:center;--f:Georgia,"Times New Roman",serif;--hs:2.45em;--hw:400;--btn:transparent;--btnc:var(--D);--btnb:.12em solid var(--D);--rad:0;--top:.25em solid var(--D);--num:block;--numc:var(--D)}
.d5,#r5:checked~.cols .full{--A:var(--accent,#0f6f8f);--D:var(--deep,#0f3a4e);--P:var(--page,#e6f1f3);--B:var(--bright,#ffc629);--hero:var(--B);--heroc:var(--D);--hs:3.3em;--tp:1.7em;--btn:var(--D);--rad:0}
.d6,#r6:checked~.cols .full{--A:var(--accent,#5b47a5);--D:var(--deep,#2c2159);--P:var(--page,#efecf8);--B:var(--bright,#f4b6d2);--al:center;--f:Georgia,"Times New Roman",serif;--hs:2.2em;--hw:400;--btn:var(--A);--rad:.25em;--frame:.6em solid var(--D);--tick:block}
.d7,#r7:checked~.cols .full{--A:var(--accent,#2f6d4a);--D:var(--deep,#173b28);--P:var(--page,#eaf2ec);--B:var(--bright,#cde87a);--hs:2em;--btn:var(--A);--rad:.5em;--ruled:block;--num:grid;--numbg:var(--A);--numc:#fff}
.d8,#r8:checked~.cols .full{--A:var(--accent,#5b47a5);--D:var(--deep,#2c2159);--P:#15112b;--B:var(--bright,#f4b6d2);--paper:var(--D);--ink:#e9e6f2;--strong:#fff;--soft:#c9c3dd;--hs:2.45em;--headc:#fff;--opic:3;--picc:#c9c3dd;--btn:var(--B);--btnc:var(--D);--rad:9em;--bar:var(--B)}
.d9,#r9:checked~.cols .full{--A:var(--accent,#b83a1b);--D:var(--deep,#4a1a10);--P:var(--page,#fbeee8);--B:var(--bright,#ffb199);--f:Georgia,"Times New Roman",serif;--hs:1.5em;--hw:400;--btn:var(--A);--rad:.25em;--w:33.75em;--stripe:block}
.d10,#r10:checked~.cols .full{--A:var(--accent,#0f6f8f);--D:var(--deep,#0f3a4e);--P:var(--page,#e6f1f3);--B:var(--bright,#ffc629);--hero0:var(--D);--heroc:#fff;--hs:1.85em;--hp:1.7em;--btn:var(--A);--rad:.4em}
.m{display:block;background:var(--P);padding:1.5em .5em;font-family:var(--f,Arial,Helvetica,sans-serif);line-height:1.6;color:var(--ink,#24313a);text-align:var(--al,start)}
.m>span:first-child{display:flex;flex-direction:column;gap:var(--gap,0);max-width:var(--w,37.5em);margin:auto;background:var(--paper,#fff);border:var(--frame,0);border-top:var(--frame,var(--top,0))}
.m i,.m .s{display:block;font-style:normal;padding:0 2.5em 1.5em}
.m .s{border-radius:var(--card,0)}
.d3 .m .s,.d3.m .s,#r3:checked~.cols .full .s{background:#fff;padding-top:1.6em}
.m .stripe{display:var(--stripe,none);height:.6em;padding:0;background:repeating-linear-gradient(90deg,var(--A) 0 2em,transparent 2em 3.4em,var(--D) 3.4em 5.4em,transparent 5.4em 6.8em)}
.m .brand{order:1;padding:1.5em 2.1em 1.1em;font-size:1.2em;line-height:1.3;font-weight:700;color:var(--heroc,var(--strong,var(--D)))}
.m .s.brand{background:var(--hero0,var(--hero,none))!important;margin-bottom:var(--under,0)}
.m .rule{order:1;display:var(--ruled,none);padding:0;margin:0 2.5em .6em;border-top:.2em solid var(--B)}
.m .tick{order:1;display:var(--tick,none);padding-bottom:1.2em}
.m .tick span{display:inline-block;width:5.6em;background:var(--P);border-radius:.5em;overflow:hidden;color:var(--D);line-height:1.2}
.m .tick span::before{content:var(--w-month);display:block;background:var(--A);color:#fff;font-weight:700;padding:.35em 0;font-size:1.05em}
.m .tick span::after{content:var(--w-day);display:block;font-size:2.4em;padding:.15em 0 .2em}
.m .head{order:2;background:var(--hero,none);padding-top:var(--hp,.8em)}
.m .head strong{display:block;font-size:var(--hs);line-height:1.14;font-weight:var(--hw,700);color:var(--headc,var(--D));text-wrap:balance}
.m .pic{display:var(--show-picture,block);order:var(--opic,4);background:var(--picg,none);padding:0 var(--picx,2.5em) 1.8em;font-size:1em;color:var(--picc,#4d5c64)}
.m .pic u{--l:color-mix(in srgb,var(--A) 16%,#fff);--h:color-mix(in srgb,var(--A) 38%,#fff);display:block;aspect-ratio:16/8.6;border-radius:var(--picr,.6em);background:var(--picture) center/cover no-repeat,linear-gradient(90deg,var(--l) 0 33.4%,var(--B) 0 66.7%,var(--l) 0) 0 0/50.1% 33.5% repeat-x,linear-gradient(90deg,var(--A) 0 33.4%,var(--h) 0 66.7%,var(--B) 0) 0 50%/50.1% 33.5% repeat-x,linear-gradient(90deg,var(--B) 0 33.4%,var(--l) 0 66.7%,var(--h) 0) 0 100%/50.1% 33.5% repeat-x}
.m .pic small{display:block;font-size:.88em;padding:.6em 0 0}
.m .text{order:4;padding-top:var(--tp,.3em)}
.m .pts{order:5;list-style:none;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(9.6em,1fr));gap:1em;font-size:.94em;counter-reset:n}
.m .pts li{counter-increment:n;border-top:.25em solid var(--bar,var(--A));padding-top:.6em}
.m .pts b,.m .text b{color:var(--strong,var(--D))}
.d4 .pts,.d7 .pts,#r4:checked~.cols .full .pts,#r7:checked~.cols .full .pts{grid-template-columns:1fr!important;text-align:start}
#r4:checked~.cols .full li,#r7:checked~.cols .full li{border:0;padding:0 0 0 3.4em;position:relative;min-height:2.4em}
#r4:checked~.cols .full li::before,#r7:checked~.cols .full li::before{content:counter(n);position:absolute;inset-inline-start:0;top:.1em;width:2em;height:2em;border-radius:50%;display:grid;place-items:center;background:var(--numbg,none);color:var(--numc);font-weight:700}
#r4:checked~.cols .full li::before{font:italic 2em/1 Georgia,serif;width:1em;height:1em}
.m .btn{order:6}
.m .btn a,.m .btn u{display:inline-block;padding:.9em 1.85em;border-radius:var(--rad);background:var(--btn);border:var(--btnb,0);color:var(--btnc,#fff);font-weight:700;line-height:1.3;text-decoration:none}
.m .sig{order:7}
.m .foot{display:block;max-width:calc(var(--w,37.5em)*1.22);margin:auto;padding:1.8em 3.05em .6em;font-size:.82em;color:var(--soft,#4d5c64)}
.mini .brand::before{content:var(--w-brand)}
.mini .head strong::before{content:var(--w-head)}
.mini .text::before{content:var(--w-text)}
.mini .btn u::before{content:var(--w-button)}
@media(max-width:1180px){.cols{grid-template-columns:1fr}.side{position:static;max-width:640px}}
@media(max-width:520px){.wrap{padding:26px 16px 40px}.grid{grid-template-columns:1fr 1fr;gap:20px 14px}.mini{font-size:4.7px;height:214px}.full{font-size:14px}.card.best b::after{float:none;display:block}}
</style>
</head>
<body>
<div class="wrap">
<h1>Ten looks, your words</h1>
<p class="lead">Pick one to see the whole email in that look, then tell Claude its name or number.</p>
<!-- 3. Put "checked" on the look that fits best, and class="card best" on its label below. -->
<input class="r" type="radio" name="look" id="r1" checked><input class="r" type="radio" name="look" id="r2"><input class="r" type="radio" name="look" id="r3"><input class="r" type="radio" name="look" id="r4"><input class="r" type="radio" name="look" id="r5"><input class="r" type="radio" name="look" id="r6"><input class="r" type="radio" name="look" id="r7"><input class="r" type="radio" name="look" id="r8"><input class="r" type="radio" name="look" id="r9"><input class="r" type="radio" name="look" id="r10">
<div class="cols">
<div class="grid">
<label class="card best" for="r1"><span class="mini m d1"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>1. Spotlight</b>Dark opening, big headline</label>
<label class="card" for="r2"><span class="mini m d2"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>2. Film first</b>Picture edge to edge, words centered</label>
<label class="card" for="r3"><span class="mini m d3"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>3. Cards</b>Each part on its own card</label>
<label class="card" for="r4"><span class="mini m d4"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>4. Editorial</b>Magazine style, numbered points</label>
<label class="card" for="r5"><span class="mini m d5"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>5. Big statement</b>One huge line on a bright ground</label>
<label class="card" for="r6"><span class="mini m d6"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>6. Invitation</b>Framed, with the date up front</label>
<label class="card" for="r7"><span class="mini m d7"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>7. Step by step</b>Points as a numbered path</label>
<label class="card" for="r8"><span class="mini m d8"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>8. Night</b>Dark from top to bottom</label>
<label class="card" for="r9"><span class="mini m d9"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>9. Letter</b>Reads like a note from a person</label>
<label class="card" for="r10"><span class="mini m d10"><span><i class="stripe"></i><i class="s brand"></i><i class="rule"></i><i class="s tick"><span></span></i><i class="s head"><strong></strong></i><i class="s text"></i><i class="s pic"><u></u></i><i class="s btn"><u></u></i></span></span><b>10. Clean banner</b>Simple logo bar and one column</label>
</div>
<div class="side">
<!-- 4. The whole email, written once. Leave out the parts it does not have. -->
<div class="inbox"><b>Your routes now re-plan themselves</b><span>A road closes, and your drivers get a new route.</span></div>
<div class="full m"><span>
<i class="stripe"></i>
<i class="s brand">Kestrel</i><i class="rule"></i>
<i class="s tick"><span></span></i>
<i class="s head"><strong>A road closes. Your route is already fixed.</strong></i>
<i class="s text">Hi there,<br><br>Until now, a closed road meant a phone call to dispatch. Kestrel Routes spots the closure and sends the driver a new route.</i>
<i class="s pic"><u></u><small>&#9654;&#xFE0E; Watch the video</small></i>
<ol class="s pts">
<li><b>Same stops</b><br>Nobody on the list gets skipped.</li>
<li><b>Updated times</b><br>Customers see the new arrival time.</li>
<li><b>No calls</b><br>The driver taps once to accept.</li>
</ol>
<i class="s btn"><a>See how it works</a></i>
<i class="s sig">Maya Torres<br>Product marketing, Kestrel</i>
</span><span class="foot">Kestrel, 14 Wharf Lane, Bristol<br>You get this email because you signed up for product news.</span></div>
</div>
</div>
</div>
</body>
</html>
```
