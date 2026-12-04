# Free offers that capture email, built by gen.py. NOT linked from the menu or other pages (Brad's choice):
# share the links in posts.
#   /reality-check    College Golf Reality Check: instant personal report, full report after name + email (Kajabi Letter list)
#   /schedule-review  Free 2027 Tournament Schedule Review: request goes to Formspree (Brad's inbox) + Kajabi Letter list
# Numbers in the Reality Check come from Brad's article "Stop Chasing Strong Fields" (Dec 4, 2026):
# Junior Golf Scoreboard signings list, classes 2023-2027 (see _source/data/signings-analysis.md). Swing speed: Brad's D1 benchmarks.
import os

KAJABI_FORM = 'https://www.lighthousegolfparent.com/forms/2149766365/embed.js'   # same list as the Letter sign-up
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
@media(max-width:600px){.tool .card,.tool .hl,.tool .cta{padding:22px 18px}.tool table.lv{font-size:14.5px}.tool table.lv td,.tool table.lv th{padding:9px 5px}}
"""

KAJABI_HTML = '<iframe name="kjSink" title="Newsletter signup" hidden tabindex="-1" style="display:none"></iframe><div hidden aria-hidden="true" id="kjBox"><script src="' + KAJABI_FORM + '"></script></div>'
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
  <div class="hl"><div class="ey">Your Reality Check</div><b class="big" id="rcHead"></b><p id="rcSub"></p></div>
  <div class="card gate" id="rcGate">
    <h3>Get the full report, free</h3>
    <p class="lead2">Where <span class="pn">your player</span> stands at every level, the pace needed to get there, what to do this year, and what the AJGA, swing speed and grades mean for your search.</p>
    <form class="fl-f" id="rcMail" novalidate style="margin-top:14px">
      <input type="text" id="rcN" placeholder="Your first name" autocomplete="given-name" aria-label="Your first name" required>
      <input type="email" id="rcE" placeholder="Your email" autocomplete="email" aria-label="Your email" required>
      <button type="submit" class="btn gold">Show the full report</button>
    </form>
    <p class="note">You&rsquo;ll also get the Lighthouse Letter from me every Tuesday. Unsubscribe anytime.</p>
    <p class="err" id="rcMErr"></p>
  </div>
  <div id="rcFull" class="hide">
    <div class="card"><h3>Where <span class="pn">your player</span> stands at every level</h3>
      <p>Typical (median) scoring differential at signing, from <span id="rcCap"></span> college signings on the Junior Golf Scoreboard list, classes of 2023 to 2027.</p>
      <table class="lv"><tr><th>Level</th><th style="text-align:right">Typical at signing</th><th style="text-align:right">Strokes to go</th></tr><tbody id="rcRows"></tbody></table>
      <p class="note"><b>These numbers are as of signing date.</b> Numbers are normally higher when players are offered and commit.</p>
      <p class="note" id="rcGirls"></p>
    </div>
    <div class="card door"><h3>That number gets you in the door. It doesn&rsquo;t get you the offer.</h3>
      <p>A scoring differential tells a college coach whether to look. What earns the offer is everything they see once they start looking:</p>
      <ul class="looks" id="rcDoor"></ul>
      <p>These are the questions every college coach is asking about <span class="pn">your player</span>, whether you hear them or not.</p>
    </div>
    <div class="card"><h3>The pace</h3><div id="rcPace"></div></div>
    <div class="card"><h3>What to do in <span id="rcGr"></span></h3><ol class="todo" id="rcTodo"></ol></div>
    <div class="card"><h3>The AJGA</h3><div id="rcAjga"></div></div>
    <div class="card"><h3>The right tournament schedule</h3><div id="rcSched"></div></div>
    <div class="card hide" id="rcGpaC"><h3>Grades</h3><div id="rcGpa"></div></div>
    <div class="cta"><b id="rcCtaH"></b><p id="rcCtaP"></p>
      <div class="btns" style="margin-top:18px"><a class="btn gold" href="/apply" id="rcCtaB">Tell me about your player</a></div>
    </div>
  </div>
</div>
"""

RC_JS = r"""
(function(){
var LVB=[['Power conference Division I (SEC, ACC, Big Ten, Big 12)','Power conference Division I',-4.2],['Other Division I','Other Division I',-2.0],['Division II','Division II',0.2],['Division III','Division III',0.8]];
var LVG=[['Power conference Division I (SEC, ACC, Big Ten, Big 12)','Power conference Division I',-3.6],['Other Division I','Other Division I',0.0],['Division III','Division III',3.0],['Division II','Division II',3.4]];
var LV=LVB, NSIG='1,919', WHO='boys';
var YEARS={'7th or younger':5,'8th':4,'9th':3,'10th':2,'11th':1,'12th':0};
var TODO={
 young:['Start a plan now. Middle school is the best time to start one, and earlier is better.','Pick events where NAME can lower HIS scoring differential, not the ones with the strongest fields.','Earn AJGA Performance Stars early on state and regional tours. The cutoffs keep rising.'],
 '9th':['Start the recruiting timeline now, so there&rsquo;s no panic junior year.','Pick events where NAME can lower HIS scoring differential, and start earning AJGA Performance Stars on state and regional tours.','Start a wide school list: Division I, II, III and NAIA, built on fit, not on logos.'],
 '10th':['June 15 after sophomore year is the first day Division I coaches can call, text, email or make a verbal offer. Have NAME&rsquo;s emails, golf r&eacute;sum&eacute; and swing video ready before then.','Plan summer events where NAME can score and be seen. Many coaches wait until they&rsquo;ve seen summer results.','Keep the school list wide: Division I, II, III and NAIA, built on fit, not on logos.'],
 '11th':['Visits open August 1 before junior year. Build visits around tournaments when you can, and let NAME send the emails. Coaches notice who is driving the bus.','When a coach is interested, get three answers: Is there a real roster spot? What money is being offered? What is the path to playing?','Keep the list wide. Roster spots are harder to get, so build it on fit across Division I, II, III and NAIA.'],
 '12th':['Not signing in the fall is normal. Many players find their school in the spring or summer of senior year.','Before NAME signs, read the athletics aid agreement together: how much aid, for how long, and what conditions apply.','When a coach is interested, get three answers: Is there a real roster spot? What money is being offered? What is the path to playing?']
};
function $(i){return document.getElementById(i);}
function LN(i){ return i===0 ? 'power-conference Division I' : LV[i][1]; }
function num(v){ if(v==null) return NaN; v=String(v).trim().replace(/−/g,'-').replace(',', '.'); if(v==='') return NaN; return parseFloat(v); }
function fmt(d){ var a=Math.abs(d).toFixed(1); return d<0 ? '−'+a : (d>0 ? '+'+a : '0.0'); }
function st(n){ n=Math.round(n*10)/10; return n.toFixed(1)+(n===1?' stroke':' strokes'); }
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
var D=null;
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
  D={name:name,diff:diff,last:last,speed:speed,stars:stars,gpa:gpa,grade:grade,target:target,gender:gender};
  document.querySelectorAll('.pn').forEach(function(x){x.textContent=name==='Your player'?'your player':name;});
  var head, sub;
  var ti=-1; LV.forEach(function(l,i){ if(target===l[1]) ti=i; });
  if(ti>=0){ var gap=diff-LV[ti][2];
    if(gap>0.05){ head=esc(name)+' is '+st(gap)+' from the typical '+LN(ti)+' signing differential.'; }
    else { head=esc(name)+' is already at the typical '+LN(ti)+' signing level.'; }
  } else { var best=0, bd=99; LV.forEach(function(l,i){ var d=Math.abs(diff-l[2]); if(d<bd){bd=d;best=i;} });
    head='Today, '+(name==='Your player'?'your player':esc(name))+'&rsquo;s scoring differential is closest to the typical '+LN(best)+' signing level.'; }
  sub='Scoring differential '+fmt(diff)+', against '+NSIG+' real college signings of '+WHO+'. The full report shows every level, the pace '+(name==='Your player'?'your player':esc(name))+' needs, and what to do this year.';
  $('rcHead').innerHTML=head; $('rcSub').innerHTML=sub;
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
  var HIS=D.gender==='Girl'?'her':'his', HE=D.gender==='Girl'?'she':'he', HIM=D.gender==='Girl'?'her':'him';
  var d=D, nm=d.name==='Your player'?'your player':esc(d.name), Nm=esc(d.name);
  var rows=''; LV.forEach(function(l){ var gap=d.diff-l[2]; rows+='<tr'+(d.target===l[1]?' class="me"':'')+'><td>'+l[0]+'</td><td class="n">'+fmt(l[2])+'</td><td class="n">'+(gap>0.05?(Math.round(gap*10)/10).toFixed(1):'At or better')+'</td></tr>'; });
  $('rcRows').innerHTML=rows;
  $('rcCtaH').innerHTML='I could be the head coach of '+Nm+'&rsquo;s golf journey.';
  $('rcCtaP').innerHTML=(HIS.charAt(0).toUpperCase()+HIS.slice(1))+' swing coach handles the swing. I handle the other 80%: everything college coaches look for beyond the number. Together we&rsquo;d build a plan so '+HE+' gets better, has fun, and realizes '+HIS+' dream.</p><p>Tell me about '+Nm+' and I&rsquo;ll get back to you within two working days to see if we might be a good fit.';
  $('rcCtaB').innerHTML='Tell me about '+Nm;
  $('rcDoor').innerHTML=[
    ['Fundamentals','Is '+Nm+'&rsquo;s game sound enough to hold up under pressure?'],
    ['Progression and development','Is '+HE+' getting better every year, with room to keep going?'],
    ['Speed','Does '+HE+' have the length to play the longer courses college golf is played on?'],
    ['Coachability','Does '+HE+' listen, try it, and keep learning?'],
    ['Discipline','Does '+HE+' show up on time, do the work nobody sees, and take care of '+HIS+' academics?'],
    ['Composure','Is '+HE+' emotionally calm during a tournament, and does '+HE+' make good decisions on the course?'],
    ['Team fit','Will '+HE+' help the culture, stay out of the drama, and fit in with the players already on the team?'],
    ['Parents','Coaches are constantly evaluating parents, too. Are you helping or hurting '+Nm+' in the recruiting process? If you&rsquo;re hurting, it&rsquo;s not too late to change.']
  ].map(function(x){return '<li><b>'+x[0]+'.</b> '+x[1]+'</li>';}).join('');
  $('rcCap').textContent = NSIG+' '+WHO+'\u2019';
  $('rcGirls').textContent = d.gender==='Girl' ? 'Girls\u2019 numbers are different from boys\u2019: the gap between power-conference and other Division I schools is bigger, and Division III signings came in slightly better than Division II.' : 'Each level is about a stroke and a half to two strokes apart. In the class that just signed, not one boy worse than \u22121 signed with a power-conference school.';
  var yrs=YEARS[d.grade], p='';
  var ti=-1; LV.forEach(function(l,i){ if(d.target===l[1]) ti=i; });
  if(yrs===0){ p+='<p>'+Nm+' is a senior, so this is about the next few months, not years. Many players find their school in the spring or summer of senior year.</p>'; }
  else { p+='<p>'+Nm+' has about <b>'+yrs+(yrs===1?' year':' years')+'</b> of development left before the fall of senior year'+(d.grade==='7th or younger'?' (more if '+HE+'&rsquo;s younger)':'')+'.</p>';
    if(ti>=0){ var gap=d.diff-LV[ti][2]; if(gap>0.05){ p+='<p>To reach the typical '+LN(ti)+' level by then, '+nm+' needs to improve about <b>'+st(gap/yrs)+' a year</b>.</p>'; } }
  }
  if(!isNaN(d.last)){
    var imp=d.last-d.diff;
    if(imp>0.05){ p+='<p>Over the last year, '+nm+' improved <b>'+st(imp)+'</b> (from '+fmt(d.last)+' to '+fmt(d.diff)+').';
      if(yrs>0 && d.diff-imp*yrs<=LV[0][2]){ var yNeed=(d.diff-LV[0][2])/imp;
        p+=' At that pace, '+nm+' would reach the typical '+LN(0)+' level '+(yNeed<=0.05?'now':'within about '+(Math.round(yNeed*2)/2).toString().replace('.5','\u00bd')+(yNeed>1.25?' years':' year'))+'. Most players don&rsquo;t keep the same pace every year, so treat this as a rough guide, not a promise.'; }
      else if(yrs>0){ var proj=d.diff-imp*yrs, reach=-1; for(var i=LV.length-1;i>=0;i--){ if(proj<=LV[i][2]) reach=i; }
        var lvl;
        if(reach===0) lvl='at or better than the typical '+LN(0)+' level';
        else if(reach>0) lvl='at or better than the typical '+LN(reach)+' level, and '+st(proj-LV[reach-1][2])+' from the typical '+LN(reach-1)+' level';
        else lvl=st(proj-LV[LV.length-1][2])+' from the typical '+LN(LV.length-1)+' level';
        p+=' At that pace, '+nm+' would be about <b>'+fmt(proj)+'</b> by senior fall: '+lvl+'. Most players don&rsquo;t keep the same pace every year, so treat this as a rough guide, not a promise.'; }
      p+='</p>'; }
    else { p+='<p>'+Nm+'&rsquo;s scoring differential didn&rsquo;t improve over the last year ('+fmt(d.last)+' then, '+fmt(d.diff)+' now). That&rsquo;s the first thing a plan has to change: practice that&rsquo;s measured, and a schedule where '+nm+' can score.</p>'; }
  } else { p+='<p class="note">Add last year&rsquo;s differential next time to see '+nm+'&rsquo;s pace.</p>'; }
  $('rcPace').innerHTML=p;
  var g=d.grade, key=(g==='7th or younger'||g==='8th')?'young':g;
  $('rcGr').textContent = g==='7th or younger' ? 'middle school' : g+' grade';
  $('rcTodo').innerHTML=TODO[key].map(function(t){return '<li>'+t.replace(/NAME/g,nm).replace(/HIS/g,HIS)+'</li>';}).join('');
  var a='';
  if(d.stars===0) a+='<p>'+Nm+' doesn&rsquo;t have AJGA Performance Stars yet. Most AJGA Opens fill through Performance Stars, and the cutoffs keep rising. Earn stars early on state and regional tours.</p>';
  else if(!isNaN(d.stars)) a+='<p>'+Nm+' has <b>'+d.stars+'</b> AJGA Performance '+(d.stars===1?'Star':'Stars')+'. Most AJGA Opens fill through Performance Stars, and the cutoffs keep rising. Compare your stars to last year&rsquo;s cutoffs, leave a cushion, and plan to qualify when you&rsquo;re short.</p>';
  else a+='<p>Most AJGA Opens fill through Performance Stars, and the cutoffs keep rising. Earn stars early on state and regional tours.</p>';
  if(d.gender==='Girl') a+='';
  else if(d.diff<=-2.5) a+='<p>In the boys&rsquo; signings data, for players between about −2.5 and −4, a strong AJGA ranking went with more offers from the top programs. That&rsquo;s exposure: playing where the top coaches watch.</p>';
  else if(d.diff>-1) a+='<p>In the boys&rsquo; signings data, for players worse than −1, an AJGA ranking went with more Division I offers: those with one signed Division I about 47% of the time, against 17% without one. Being in those fields helps players get seen.</p>';
  else a+='<p>The AJGA still matters, but in the signings data, scoring differential lined up with where a player signed better than AJGA rank did. Lower the differential first.</p>';
  $('rcAjga').innerHTML=a;
  $('rcSched').innerHTML='<p>Where '+Nm+' plays matters as much as how much. The right schedule helps '+HIM+' develop and gets '+HIM+' seen by the right coaches. The wrong one costs money, confidence and strokes.</p>'+
    '<ul class="looks">'+
    '<li><b>Pick courses, not fields.</b> Choose courses that fit '+HIS+' game, where '+HE+' has a real chance to lower '+HIS+' scoring differential. Strength of field is the wrong place to start.</li>'+
    '<li><b>One stretch in five.</b> About one event in five should be a stretch: a stronger field, in front of the coaches '+HE+' wants to play for.</li>'+
    '<li><b>Leave room to get better.</b> Time to recover and train between events. Tired kids don&rsquo;t play well, however good the field.</li>'+
    '<li><b>Make sure '+HE+' can get in.</b> AJGA stars, rankings and qualifiers decide who plays where. Plan for the events '+HE+'&rsquo;s short for.</li>'+
    '</ul><p><a href="/schedule-review" style="color:var(--gold);font-weight:600;text-decoration:none">Want my eyes on '+Nm+'&rsquo;s 2027 schedule? Free for the first 20 families before January 15 &rarr;</a></p>';
  if(!isNaN(d.gpa)){ $('rcGpaC').classList.remove('hide');
    $('rcGpa').innerHTML='<p>GPA: <b>'+d.gpa.toFixed(2)+'</b>. College coaches recruit students, not just scores. Build the school list on both: '+nm+'&rsquo;s level, academics, goals and the kind of school '+HE+'&rsquo;ll thrive at.</p>'; }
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
SR_LOOKS = """<ul class="looks">
<li><b>Does the course fit your player&rsquo;s game?</b> A long, demanding course can be the best thing that ever happened to a long hitter, and bury a short one.</li>
<li><b>Is there a real chance to lower their scoring differential?</b> Some courses play easier than their rating, some harder. I look at what the field has actually shot there.</li>
<li><b>Does it fit their calendar?</b> High school season, school, rest weeks. Tired kids don&rsquo;t play well, however good the field.</li>
<li><b>Is it a reasonable trip?</b> Where the travel money is worth it, and where it isn&rsquo;t.</li>
<li><b>Can they get in?</b> AJGA stars, rankings and qualifiers, and a plan for the events they&rsquo;re short for.</li>
</ul>"""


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
{KAJABI_HTML}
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
      .replace('__F_DIFF__', fld('diff', 'Scoring differential', ph='e.g. -1.5 or 3.2', hint='optional', req=False))
      .replace('__F_STARS__', fld('stars', 'AJGA Performance Stars', ph='e.g. 2', hint='optional', req=False))
      .replace('__F_EVENTS__', fld('events', 'The 2027 events you&rsquo;re considering', kind='textarea', ph='One per line, with dates if you have them. A rough list is fine.'))
      .replace('__F_GOAL__', fld('goal', 'What is 2027 about for your player?', kind='textarea', ph='Getting recruited, earning AJGA stars, a state title, lowering their differential. Optional.', req=False)))
    body = ('<div class="card"><h3>What I look at in every event</h3>' + SR_LOOKS + '</div>'
            '<div class="card"><h2>Send me your schedule</h2>' + sr + '</div>')
    out = _page(g, 'schedule-review', 'Free 2027 Tournament Schedule Review', 'Free &middot; 20 families &middot; until January 15',
                'Free 2027 Tournament Schedule Review',
                'Send me your player&rsquo;s planned 2027 schedule. I&rsquo;ll send back what I&rsquo;d keep, cut and add, and why. Free for the first 20 families before January 15.',
                body, SR_JS)
    open(os.path.join(root, 'schedule-review.html'), 'w').write(out)
    print('free tools built: reality-check, schedule-review')
