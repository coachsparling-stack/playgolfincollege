# Free offers that capture email, built by gen.py. NOT linked from the menu or other pages (Brad's choice):
# share the links in posts.
#   /reality-check    College Golf Reality Check: instant personal report, full report after name + email (Kajabi Letter list)
#   /schedule-review  Free 2027 Tournament Schedule Review: request goes to Formspree (Brad's inbox) + Kajabi Letter list
# Numbers in the Reality Check come from Brad's article "Stop Chasing Strong Fields" (Dec 4, 2026):
# Junior Golf Scoreboard signings list, classes 2023-2027 (see _source/data/signings-analysis.md). Swing speed: Brad's D1 benchmarks.
import os

# Kajabi forms (Dec 2026): each starts the Lighthouse Letter Welcome sequence (so they get the Letter) and adds a source tag.
KAJABI_FORMS = {'reality-check': 2149804321,   # 'Reality Check Signup' -> tag Reality Check
                'schedule-review': 2149804324} # 'Schedule Review Signup' -> tag Schedule Review
FORMSPREE = 'https://formspree.io/f/xbggrkll'

TOOLS_CSS = """
.tool{max-width:760px}
.tool .card{background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:26px 28px;margin-top:28px}
.tool .card h2{font-size:28px}
.tool .card h3{font-size:21px;margin-top:0}
.tool .lead2{font-size:17px;margin-top:8px}
.tool .hl{background:var(--navy);color:var(--navy-ink);border-radius:10px;padding:26px 28px;margin-top:28px}
.tool .hl .ey{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold2);font-weight:700}
.tool .hl b.big{display:block;font-family:var(--display);font-size:clamp(24px,3.4vw,32px);line-height:1.2;color:#fff;font-weight:600;margin-top:8px}
.tool .hl p{color:#dfe3ec;margin-top:10px;max-width:none}
.tool .gate{border-left:4px solid var(--gold)}
.tool table.lv{width:100%;border-collapse:collapse;margin-top:14px;font-size:16px}
.tool table.lv td,.tool table.lv th{padding:10px 8px;border-bottom:1px solid var(--rule);text-align:left}
.tool table.lv th{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--quiet);font-weight:700}
.tool table.lv tr.me td{font-weight:700;color:var(--navy)}
.tool table.lv td.n{text-align:right;white-space:nowrap}
.tool .card p{margin-top:10px}.tool .card h3+p{margin-top:8px}
.tool .note{font-size:14px;color:var(--quiet);margin-top:12px;max-width:none}
.tool ol.todo{margin:12px 0 0;padding-left:22px}
.tool ol.todo li{margin-top:10px}
.tool .cta{background:var(--navy);color:var(--navy-ink);border-radius:10px;padding:28px;margin-top:28px}
.tool .cta b{display:block;font-family:var(--display);font-size:25px;color:var(--gold2);font-weight:500;line-height:1.25}
.tool .cta p{color:#dfe3ec;max-width:none;margin-top:10px}
.tool .cta a.more{display:inline-block;margin-top:16px;color:var(--gold2);font-weight:600;text-decoration:none}
.tool .hide{display:none}
.tool .looks{list-style:none;padding:0;margin:14px 0 0}
.tool .looks li{padding:10px 0;border-top:1px solid var(--rule)}
.tool .looks li b{color:var(--navy)}
.tool .card.door{border-left:4px solid var(--gold)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .tool table.lv tr.me td,:root:not([data-theme="light"]) .tool .looks li b{color:#fff}}
:root[data-theme="dark"] .tool table.lv tr.me td,:root[data-theme="dark"] .tool .looks li b{color:#fff}
.tool .hero{background:var(--navy);color:var(--navy-ink);border-radius:12px;padding:30px 28px 26px;margin-top:28px;text-align:center}
.tool .hero .ey{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold2);font-weight:700}
.tool .hero .bignum{font-family:var(--display);font-size:96px;line-height:1;color:var(--gold2);font-weight:600;margin-top:14px}
.tool .hero .biglab{font-size:19px;line-height:1.35;color:#fff;margin:10px auto 0;max-width:22ch;font-weight:600}
.tool .hero .vs{display:flex;justify-content:center;gap:28px;margin-top:22px;padding-top:18px;border-top:1px solid rgba(255,255,255,.16)}
.tool .hero .vs span{display:flex;flex-direction:column;font-size:13px;color:#c9cedb;letter-spacing:.04em}
.tool .hero .vs b{font-family:var(--display);font-size:28px;color:#fff;font-weight:600;line-height:1.1}
.tool .hero .src{font-size:13px;color:#aab1c4;margin:14px 0 0;max-width:none}
.tool .ladder{margin-top:14px}
.tool .ladder .rung{display:grid;grid-template-columns:1fr auto 96px;gap:10px;align-items:center;padding:12px 4px;border-top:1px solid var(--rule)}
.tool .ladder .rung:first-child{border-top:0}
.tool .ladder .lv{font-weight:600;color:var(--navy)}
.tool .ladder .lv small{display:block;font-weight:400;font-size:12.5px;color:var(--quiet)}
.tool .ladder .ty{font-variant-numeric:tabular-nums;color:var(--ink)}
.tool .ladder .gp{white-space:nowrap;text-align:right;font-weight:700;color:var(--gold);font-variant-numeric:tabular-nums}
.tool .ladder .rung.past .lv,.tool .ladder .rung.past .ty{color:var(--quiet);font-weight:400}
.tool .ladder .rung.past .gp{color:var(--quiet)}
.tool .ladder .rung.tgt{background:var(--card);border-radius:8px;border-top-color:transparent}
.tool .ladder .you{display:flex;justify-content:space-between;align-items:center;margin:6px 0;padding:10px 14px;border-radius:999px;background:var(--gold);color:#fff;font-weight:700}
.tool .ladder .you b{font-variant-numeric:tabular-nums}
.tool .tiles{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}
.tool .tiles div{background:var(--card);border-radius:10px;padding:16px}
.tool .tiles b{display:block;font-family:var(--display);font-size:38px;line-height:1;color:var(--navy);font-weight:600}
.tool .tiles span{display:block;font-size:14px;color:var(--quiet);margin-top:6px;line-height:1.35}
.tool ol.todo a{color:var(--gold);font-weight:600;text-decoration:none;white-space:nowrap}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .tool .ladder .lv,:root:not([data-theme="light"]) .tool .tiles b{color:#fff}}
:root[data-theme="dark"] .tool .ladder .lv,:root[data-theme="dark"] .tool .tiles b{color:#fff}
@media(max-width:600px){.tool .hero .bignum{font-size:84px}.tool .ladder .rung{grid-template-columns:1fr auto 86px}}
@media(max-width:600px){.tool .card,.tool .hl,.tool .cta{padding:22px 18px}.tool table.lv{font-size:14.5px}.tool table.lv td,.tool table.lv th{padding:9px 5px}}
"""

def KAJABI_HTML(name):
    return '<iframe name="kjSink" title="Newsletter signup" hidden tabindex="-1" style="display:none"></iframe><div hidden aria-hidden="true" id="kjBox"><script src="https://www.lighthousegolfparent.com/forms/' + str(KAJABI_FORMS[name]) + '/embed.js"></script></div>'
KAJABI_JS = """
function kjJoin(n,m){ try{ var k=document.querySelector('#kjBox form'); if(!k) return false;
  k.querySelector('[name="form_submission[name]"]').value=n; k.querySelector('[name="form_submission[email]"]').value=m;
  k.removeAttribute('data-parsley-validate'); k.target='kjSink'; if(k.requestSubmit) k.requestSubmit(); else k.submit();
  try{ localStorage.setItem('pgicLetterJoined','1'); }catch(x){} return true; }catch(e){ return false; } }
function okEmail(m){ return /^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(m); }
"""

# ---------------------------------------------------------------- Reality Check
RC_FORM = """
<form class="form" id="rc" novalidate>
<div class="row">__F_NAME__ __S_GENDER__</div>
<div class="row">__S_GRADE__ __S_TARGET__</div>
<div class="row">__F_DIFF__ __F_LAST__</div>
<div class="row">__F_SPEED__ __F_STARS__</div>
<div class="row">__F_GPA__<div></div></div>
<div class="submit"><button class="btn gold" type="submit">Show my Reality Check</button><span class="err" id="rcErr"></span></div>
</form>
"""

RC_RESULT = """
<div id="rcOut" class="hide">
  <div class="hero" id="rcHero"></div>
  <div class="card gate" id="rcGate">
    <h3>See the full picture, free</h3>
    <p class="lead2">Where <span class="pn">your player</span> sits on the ladder, the pace needed, what college coaches look for beyond the number, and the next three moves.</p>
    <form class="fl-f" id="rcMail" novalidate style="margin-top:14px">
      <input type="text" id="rcN" placeholder="Your first name" autocomplete="given-name" aria-label="Your first name" required>
      <input type="email" id="rcE" placeholder="Your email" autocomplete="email" aria-label="Your email" required>
      <button type="submit" class="btn gold">Show the full report</button>
    </form>
    <p class="note">You&rsquo;ll also get the Lighthouse Letter from me every Tuesday. Unsubscribe anytime.</p>
    <p class="err" id="rcMErr"></p>
  </div>
  <div id="rcFull" class="hide">
    <div class="card"><h3>The ladder</h3><div class="ladder" id="rcLadder"></div><p class="note" id="rcLNote"></p></div>
    <div class="card door"><h3>That number gets you in the door. It doesn&rsquo;t get you the offer.</h3>
      <p>A scoring differential tells a college coach whether to look. What earns the offer is everything they see once they start looking:</p>
      <ul class="looks" id="rcDoor"></ul>
      <p>These are the questions every college coach is asking about <span class="pn">your player</span>, whether you hear them or not.</p>
    </div>
    <div class="card"><h3>The pace</h3><div class="tiles" id="rcTiles"></div><p id="rcVerdict"></p></div>
    <div class="card"><h3 id="rcMovesH"></h3><ol class="todo" id="rcMoves"></ol></div>
    <div class="cta"><b id="rcCtaH"></b><p id="rcCtaP"></p>
      <div class="btns" style="margin-top:18px"><a class="btn gold" href="/apply" id="rcCtaB">Tell me about your player</a></div>
    </div>
  </div>
</div>
"""

RC_JS = r"""
(function(){
var LVB=[['Power conference Division I','SEC &middot; ACC &middot; Big Ten &middot; Big 12',-4.2,'Power conference Division I'],['Other Division I','',-2.0,'Other Division I'],['Division II','',0.2,'Division II'],['Division III','',0.8,'Division III']];
var LVG=[['Power conference Division I','SEC &middot; ACC &middot; Big Ten &middot; Big 12',-3.6,'Power conference Division I'],['Other Division I','',0.0,'Other Division I'],['Division III','',3.0,'Division III'],['Division II','',3.4,'Division II']];
var LV=LVB, NSIG='1,919', WHO='boys';
var YEARS={'7th or younger':5,'8th':4,'9th':3,'10th':2,'11th':1,'12th':0};
var TODO={
 young:['Start a plan now. Middle school is the best time to start one, and earlier is better.'],
 '9th':['Start the recruiting timeline now, so there&rsquo;s no panic junior year, and start a wide school list: Division I, II, III and NAIA, built on fit, not on logos.'],
 '10th':['June 15 after sophomore year is the first day Division I coaches can call, text, email or make a verbal offer. Have NAME&rsquo;s emails, golf r&eacute;sum&eacute; and swing video ready before then.'],
 '11th':['Visits open August 1 before junior year. Build visits around tournaments when you can, and let NAME send the emails. Coaches notice who is driving the bus.'],
 '12th':['Not signing in the fall is normal. Many players find their school in the spring or summer of senior year.','Before NAME signs, read the athletics aid agreement together: how much aid, for how long, and what conditions apply.','When a coach is interested, get three answers: Is there a real roster spot? What money is being offered? What is the path to playing?']
};
function $(i){return document.getElementById(i);}
function LN(i){ return i===0 ? 'power-conference Division I' : LV[i][0]; }
function num(v){ if(v==null) return NaN; v=String(v).trim().replace(/−/g,'-').replace(',', '.'); if(v==='') return NaN; return parseFloat(v); }
function fmt(d){ var a=Math.abs(d).toFixed(1); return d<0 ? '−'+a : (d>0 ? '+'+a : '0.0'); }
function r1(n){ return (Math.round(n*10)/10).toFixed(1); }
function half(n){ var h=Math.round(n*2)/2; return (h<1?'½':String(Math.floor(h))+(h%1?'½':'')); }
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
var D=null;
function targetIndex(diff,target){
  var ti=-1; LV.forEach(function(l,i){ if(target===l[3]) ti=i; });
  if(ti>=0) return ti;
  var best=0; for(var i=LV.length-1;i>=0;i--){ if(LV[i][2]<diff){ best=i; break; } }   // not sure: the next rung up
  return best;
}
$('rc').addEventListener('submit',function(e){
  e.preventDefault(); var err=$('rcErr'); err.style.display='none';
  var name=$('rc_name').value.trim(), diff=num($('rc_diff').value), last=num($('rc_last').value), speed=num($('rc_speed').value), stars=num($('rc_stars').value), gpa=num($('rc_gpa').value);
  var grade=$('rc_grade').value, target=$('rc_target').value, gender=$('rc_gender').value;
  var bad=[];
  if(!name) bad.push('first name'); if(!gender) bad.push('boy or girl'); if(!grade) bad.push('grade'); if(!target) bad.push('goal');
  if(isNaN(diff)||diff<-12||diff>40) bad.push('scoring differential now (e.g. -1.5 or 3.2)');
  if(isNaN(last)||last<-12||last>40) bad.push('scoring differential a year ago');
  if(isNaN(speed)||speed<50||speed>140) bad.push('driver club speed in mph');
  if(isNaN(stars)||stars<0||stars>30) bad.push('AJGA Performance Stars (0 if none)');
  if(isNaN(gpa)||gpa<0||gpa>5) bad.push('GPA');
  if(bad.length){ err.innerHTML='To give you an honest answer I need every box. Please fill in: '+bad.join(', ')+'.'; err.style.display='block'; return; }
  if(gender==='Girl'){ LV=LVG; NSIG='1,208'; WHO='girls'; } else { LV=LVB; NSIG='1,919'; WHO='boys'; }
  var ti=targetIndex(diff,target), gap=diff-LV[ti][2];
  D={name:name,diff:diff,last:last,speed:speed,stars:stars,gpa:gpa,grade:grade,target:target,gender:gender,ti:ti,gap:gap};
  document.querySelectorAll('.pn').forEach(function(x){x.textContent=name;});
  var N=esc(name), big, lab;
  if(gap>0.05){ big=r1(gap); lab='strokes from the typical '+LN(ti)+' signing differential'; }
  else { big='✓'; lab='already at the typical '+LN(ti)+' signing level'; }
  $('rcHero').innerHTML='<div class="ey">'+N+'&rsquo;s Reality Check</div><div class="bignum">'+big+'</div><div class="biglab">'+lab+'</div>'+
    '<div class="vs"><span><b>'+fmt(diff)+'</b>'+N+' today</span><span><b>'+fmt(LV[ti][2])+'</b>typical signee</span></div>'+
    '<p class="src">From '+NSIG+' real college signings of '+WHO+'.</p>';
  $('rcOut').classList.remove('hide'); $('rcOut').scrollIntoView({behavior:'smooth',block:'start'});
  try{ window.va && window.va('event',{name:'reality_check_run'}); }catch(x){}
});
$('rcMail').addEventListener('submit',function(e){
  e.preventDefault(); var n=$('rcN').value.trim(), m=$('rcE').value.trim(), er=$('rcMErr');
  if(!n||!okEmail(m)){ er.textContent='Please enter your first name and a valid email.'; er.style.display='block'; return; }
  er.style.display='none'; kjJoin(n,m); full(); $('rcGate').classList.add('hide');
  $('rcFull').classList.remove('hide'); $('rcFull').scrollIntoView({behavior:'smooth',block:'start'});
});
function full(){
  var d=D, Nm=esc(d.name), girl=d.gender==='Girl';
  var HIS=girl?'her':'his', HE=girl?'she':'he', HIM=girl?'her':'him';
  // ladder: best level on top, the player's marker where they sit
  var html='', placed=false;
  LV.forEach(function(l,i){
    if(!placed && d.diff<=l[2]){ html+='<div class="you"><span>'+Nm+'</span><b>'+fmt(d.diff)+'</b></div>'; placed=true; }
    var g=d.diff-l[2], cls='rung'+(i===d.ti?' tgt':'')+(g<=0.05?' past':'');
    html+='<div class="'+cls+'"><span class="lv">'+l[0]+(l[1]?'<small>'+l[1]+'</small>':'')+'</span><span class="ty">'+fmt(l[2])+'</span><span class="gp">'+(g>0.05?r1(g)+' to go':'✓')+'</span></div>';
  });
  if(!placed) html+='<div class="you"><span>'+Nm+'</span><b>'+fmt(d.diff)+'</b></div>';
  $('rcLadder').innerHTML=html;
  $('rcLNote').innerHTML='Typical (median) differential as of signing date, from '+NSIG+' '+WHO+'&rsquo; signings on the Junior Golf Scoreboard list, classes of 2023 to 2027. Numbers are normally higher when players are offered and commit.';
  // coach's questions
  $('rcDoor').innerHTML=[
    ['Fundamentals','Is '+Nm+'&rsquo;s game sound enough to hold up under pressure?'],
    ['Progression and development','Is '+HE+' getting better every year, with room to keep going?'],
    ['Speed','Does '+HE+' have the length to play the longer courses college golf is played on? '+Nm+' swings '+Math.round(d.speed)+' mph with driver; a typical Division I '+(girl?'women&rsquo;s':'men&rsquo;s')+' player swings about '+(girl?93:112)+'.'],
    ['Coachability','Does '+HE+' listen, try it, and keep learning?'],
    ['Discipline','Does '+HE+' show up on time, do the work nobody sees, and take care of '+HIS+' academics? '+Nm+' has a '+d.gpa.toFixed(2)+' GPA.'],
    ['Composure','Is '+HE+' emotionally calm during a tournament, and does '+HE+' make good decisions on the course?'],
    ['Team fit','Will '+HE+' help the culture, stay out of the drama, and fit in with the players already on the team?'],
    ['Parents','Coaches are constantly evaluating parents, too. Are you helping or hurting '+Nm+' in the recruiting process? If you&rsquo;re hurting, it&rsquo;s not too late to change.']
  ].map(function(x){return '<li><b>'+x[0]+'.</b> '+x[1]+'</li>';}).join('');
  // pace: two tiles and one verdict
  var yrs=YEARS[d.grade], imp=d.last-d.diff, gap=d.gap, t1, t2, v;
  if(gap<=0.05) t1=['✓','already at that level'];
  else if(yrs===0) t1=[r1(gap),'strokes to go, as a senior'];
  else t1=[r1(gap/yrs),'strokes a year needed to get there by senior fall'];
  if(imp>0.05) t2=[r1(imp),'strokes better than a year ago'];
  else if(imp<-0.05) t2=[r1(-imp),'strokes worse than a year ago'];
  else t2=['0.0','change over the last year'];
  if(yrs===0) v='Senior year: many players find their school in the spring or summer of senior year.';
  else if(gap<=0.05){ var nx=-1; for(var k=0;k<LV.length;k++){ if(LV[k][2]<d.diff-0.05) nx=k; }
    v = nx>=0 ? 'The next level up, '+LN(nx)+', is '+r1(d.diff-LV[nx][2])+' strokes away.' : Nm+' is at the top of the ladder. Now it&rsquo;s about everything above.';
    if(imp<=0.05) v+=' But '+HIS+' differential didn&rsquo;t improve last year, and that has to change.'; }
  else if(imp<=0.05) v=Nm+'&rsquo;s differential didn&rsquo;t improve last year. That&rsquo;s the first thing a plan has to change.';
  else if(imp*yrs>=gap) v='At last year&rsquo;s pace, '+Nm+' gets there in about '+half(gap/imp)+(gap/imp>1.25?' years':' year')+'.';
  else v='At last year&rsquo;s pace, '+Nm+' falls about '+r1(gap-imp*yrs)+' strokes short by senior fall. The plan has to speed that up.';
  $('rcTiles').innerHTML='<div><b>'+t1[0]+'</b><span>'+t1[1]+'</span></div><div><b>'+t2[0]+'</b><span>'+t2[1]+'</span></div>';
  $('rcVerdict').innerHTML=v;
  // next three moves
  var g=d.grade, key=(g==='7th or younger'||g==='8th')?'young':g, mv;
  var sched='Make sure '+Nm+'&rsquo;s tournament schedule is right for '+HIS+' development and gets '+HIM+' noticed by the right coaches. <a href="/schedule-review">Free 2027 schedule review &rarr;</a>';
  var ajga= d.stars===0 ? 'Earn AJGA Performance Stars on state and regional tours. Most AJGA Opens fill through them, and the cutoffs keep rising.'
                       : 'Compare '+Nm+'&rsquo;s '+d.stars+' AJGA Performance '+(d.stars===1?'Star':'Stars')+' to last year&rsquo;s cutoffs, leave a cushion, and plan to qualify when '+HE+'&rsquo;s short.';
  if(key==='12th') mv=TODO['12th'];
  else mv=[TODO[key][0], sched, ajga];
  $('rcMovesH').innerHTML=Nm+'&rsquo;s next three moves';
  $('rcMoves').innerHTML=mv.map(function(t){return '<li>'+t.replace(/NAME/g,Nm)+'</li>';}).join('');
  // closing
  $('rcCtaH').innerHTML='I could be the head coach of '+Nm+'&rsquo;s golf journey.';
  $('rcCtaP').innerHTML=(HIS.charAt(0).toUpperCase()+HIS.slice(1))+' swing coach handles the swing. I handle the other 80%: everything college coaches look for beyond the number. Together we&rsquo;d build a plan so '+HE+' gets better, has fun, and realizes '+HIS+' dream.</p><p>Tell me about '+Nm+' and I&rsquo;ll get back to you within two working days to see if we might be a good fit.';
  $('rcCtaB').innerHTML='Tell me about '+Nm;
}
})();
"""

# ---------------------------------------------------------------- Schedule Review
SR_FORM = """
<form class="form" id="sr" novalidate action="__FS__" method="POST">
<input type="hidden" name="_subject" value="Free 2027 schedule review request"><input type="hidden" name="request" value="Free 2027 schedule review"><input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">
<div class="row">__F_PN__ __F_EMAIL__</div>
<div class="row">__F_PLAYER__ __S_GRADE__</div>
<div class="row">__S_GENDER__ __F_HOME__</div>
<div class="row">__F_DIFF__ __F_STARS__</div>
<div class="row">__F_BUDGET__ __S_TRAVEL__</div>
__F_EVENTS__
__F_GOAL__
<p class="conf">I read every request myself and email your review back to you personally. You&rsquo;ll also get the Lighthouse Letter from me every Tuesday; unsubscribe anytime.</p>
<div class="submit"><button class="btn gold" type="submit" data-label="Send my schedule">Send my schedule</button><span class="err" id="srErr">Please fill in the required fields.</span></div>
</form>
<div class="done" id="srDone"><b>Got it. Your schedule is in my inbox.</b><p>I&rsquo;ll go through it myself and email you what I&rsquo;d keep, cut and add, and why.</p><p style="margin-top:10px">While you wait, run the free <a href="/reality-check" style="color:var(--gold2)">College Golf Reality Check</a> to see where your player stands against more than 3,100 college signings.</p><p style="margin-top:14px">Coach Spar</p></div>
"""
SR_JS = r"""
(function(){var f=document.getElementById('sr');f.addEventListener('submit',function(e){e.preventDefault();var err=document.getElementById('srErr');var btn=f.querySelector('button[type=submit]');
if(!f.checkValidity()){err.textContent='Please fill in the required fields.';err.style.display='inline';var bad=f.querySelector(':invalid');if(bad)bad.focus();return}
err.style.display='none';btn.disabled=true;btn.textContent='Sending…';
var n=(f.querySelector('[name=pname]').value||'').trim().split(' ')[0], m=(f.querySelector('[name=email]').value||'').trim();
fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}}).then(function(r){if(!r.ok)throw new Error('bad');
 if(okEmail(m)) kjJoin(n||'Golf parent',m);
 f.style.display='none';var d=document.getElementById('srDone');d.style.display='block';d.scrollIntoView({behavior:'smooth',block:'start'});
 try{ window.va && window.va('event',{name:'schedule_review_request'}); }catch(x){}
}).catch(function(){btn.disabled=false;btn.textContent=btn.getAttribute('data-label');err.textContent='Something went wrong sending this. Please try again in a minute.';err.style.display='inline';});});})();
"""
def _page(g, name, title, eyebrow, h1, sub, body, js):
    return (f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} · Play Golf In College</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Public+Sans:wght@400;600;700&display=swap">
<style>{g["CSS"]}{g["EXTRA"]}{g["FORM_CSS"]}{TOOLS_CSS}</style>{g["VAQ"]}<script defer src="/_vercel/insights/script.js"></script></head><body>
{g["NAV"]}
<header class="phero"><div class="wrap">
  <div class="eyebrow">{eyebrow}</div>
  <h1 style="margin-top:14px">{h1}</h1>
  <p>{sub}</p>
</div></header>
<section><div class="wrap" style="padding-block:8px 64px"><div class="tool">{body}</div></div></section>
{KAJABI_HTML(name)}
<script>{KAJABI_JS}{js}</script>
{g["FOOT"]}
</body></html>''')


def build(g):
    fld, sel, root = g['fld'], g['sel'], g['ROOT']
    grades = ['7th or younger', '8th', '9th', '10th', '11th', '12th']
    # Reality Check
    rc = (RC_FORM
      .replace('__F_NAME__', fld('rc_name', "Player's first name"))
      .replace('__S_GENDER__', sel('rc_gender', 'Player', ['Boy', 'Girl']))
      .replace('__S_GRADE__', sel('rc_grade', 'Grade now', grades))
      .replace('__S_TARGET__', sel('rc_target', 'Goal', ['Power conference Division I', 'Other Division I', 'Division II', 'Division III', 'Not sure yet']))
      .replace('__F_DIFF__', fld('rc_diff', 'Scoring differential now', 'text', 'e.g. -1.5 or 3.2', 'from Junior Golf Scoreboard'))
      .replace('__F_LAST__', fld('rc_last', 'Scoring differential a year ago', 'text', 'e.g. 1.8', 'from Junior Golf Scoreboard'))
      .replace('__F_SPEED__', fld('rc_speed', 'Driver club speed (mph)', 'text', 'e.g. 108', 'from a launch monitor'))
      .replace('__F_STARS__', fld('rc_stars', 'AJGA Performance Stars', 'text', 'e.g. 2', '0 if none'))
      .replace('__F_GPA__', fld('rc_gpa', 'GPA', 'text', 'e.g. 3.6')))
    intro = ('<p class="lead2" style="margin-top:0">I pulled every player on the Junior Golf Scoreboard college signings list for the classes of 2023 through 2027: '
             '1,919 boys and 1,208 girls, the scoring differential each one had when they signed, and where they went. Enter brief information about your player and in 2 minutes you&rsquo;ll see, honestly, where they stand. <b>FREE</b>.</p>')
    body = intro + '<div class="card">' + rc + '</div>' + RC_RESULT
    out = _page(g, 'reality-check', 'College Golf Reality Check', 'Free &middot; 2 minutes &middot; from Coach Spar',
                'College Golf Reality Check',
                'Where does your player really stand? Compare them with more than 3,100 real college signings, from a former Duke and Ohio State coach who has placed 167 players in college golf.',
                body, RC_JS)
    open(os.path.join(root, 'reality-check.html'), 'w').write(out)
    # Schedule Review
    sr = (SR_FORM.replace('__FS__', FORMSPREE)
      .replace('__F_PN__', fld('pname', 'Your name'))
      .replace('__F_EMAIL__', fld('email', 'Email', 'email'))
      .replace('__F_PLAYER__', fld('player', "Player's first name"))
      .replace('__S_GRADE__', sel('grade', 'Grade now', grades))
      .replace('__S_GENDER__', sel('gender', 'Player', ['Boy', 'Girl']))
      .replace('__F_HOME__', fld('home', 'Home city and state', ph='Where you drive from'))
      .replace('__F_DIFF__', fld('diff', 'Scoring differential', ph='e.g. -1.5 or 3.2', hint='from Junior Golf Scoreboard'))
      .replace('__F_STARS__', fld('stars', 'AJGA Performance Stars', ph='e.g. 2', hint='0 if none'))
      .replace('__F_BUDGET__', fld('budget', '2027 tournament budget', ph='e.g. $6,000', hint='a rough number is fine'))
      .replace('__S_TRAVEL__', sel('travel', 'How far will you travel?', ['Drive only, up to 3 hours', 'Drive only, up to 5 hours', 'Drive, and fly for a few big events', 'Anywhere it makes sense']))
      .replace('__F_EVENTS__', fld('events', 'The 2027 events you&rsquo;re considering', kind='textarea', ph='One per line, with dates if you have them. A rough list is fine.'))
      .replace('__F_GOAL__', fld('goal', 'What is 2027 about for your player?', kind='textarea', ph='Getting recruited, earning AJGA stars, a state title, lowering their differential. Optional.', req=False)))
    body = ('<div class="card"><h2>Send me your schedule</h2>'
            '<p class="lead2">I&rsquo;ll look at it the way I would as a college coach and as your player&rsquo;s development coach: does each event help them get better and get noticed?</p>'
            + sr + '</div>')
    out = _page(g, 'schedule-review', 'Free 2027 Tournament Schedule Review', 'Free &middot; 20 families &middot; until January 15',
                'Free 2027 Tournament Schedule Review',
                'Send me your player&rsquo;s planned 2027 schedule. I&rsquo;ll send back what I&rsquo;d keep, cut and add, and why. Free for the first 20 families before January 15.',
                body, SR_JS)
    open(os.path.join(root, 'schedule-review.html'), 'w').write(out)
    print('free tools built: reality-check, schedule-review')
