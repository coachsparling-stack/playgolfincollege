# Search pages: /scholarships and /questions.
# Every answer here is drawn from Brad's published Lighthouse Letters (see _source/articles/).
# Don't add facts, numbers or stories he hasn't written. Ask Brad.
# gen.py calls build(globals()) just before seo.apply().
import os, re, json, html

G = 'style="color:var(--gold);font-weight:600;text-decoration:none"'

def more(slug, label='Read the full letter'):
    return f' <a {G} href="/articles/{slug}">{label} &rarr;</a>'

CSS = """
.art h2{font-size:26px;line-height:1.2;margin:38px 0 10px}
.art .short{border-left:3px solid var(--gold);padding:4px 0 4px 18px;margin:0 0 8px;font-size:19px}
.art .note{font-size:15px;color:var(--quiet);border-top:1px solid var(--rule);padding-top:16px;margin-top:36px}
.next3{max-width:720px;margin:10px auto 30px;display:grid;gap:10px}
.next3 a{display:block;border:1px solid var(--rule);padding:16px 18px;text-decoration:none;color:var(--navy);font-weight:600}
.next3 a small{display:block;font-weight:400;color:var(--quiet);margin-top:4px}
"""

SCHOL = [
 ('How do college golf scholarships work now?',
  '<p>The rules changed in 2025. Schools in the House settlement now have roster limits instead of scholarship caps, and Division I golf rosters are capped at nine. Those schools can offer a scholarship to every player on the roster. They don\'t have to.</p>'
  '<p>So more money is allowed. That doesn\'t mean a coach has it, or will spend it on your kid. You have to ask.</p>' + more('the-coach-is-interested')),
 ('A coach is interested in my kid. Does that mean a scholarship?',
  '<p>No. Interest is great. But interest and an offer are two very different things. When a family tells me a coach is interested, I ask what happened next. Then I want three answers.</p>'
  '<ul><li><b>Is there a real roster spot?</b> Ask: "How many openings do you project for my enrollment year, and where do I stand in your recruiting plans?"</li>'
  '<li><b>What money is being offered?</b> Get the amount, what it covers, how long it lasts and what conditions apply. Then look at what your family still pays. Don\'t fill in the blanks with guesses.</li>'
  '<li><b>What is the path to playing?</b> A roster spot and a spot in the travel lineup are not the same thing. Ask how the lineup gets picked.</li></ul>' + more('the-coach-is-interested')),
 ('When can college coaches start talking to us?',
  '<p>For Division I, it\'s June 15 after sophomore year. That\'s the first day a coach can call, text, email or make a verbal offer. August 1 before junior year is when visits open. Division II coaches can communicate any time. Division III and NAIA set their own timelines.</p>'
  '<p>If June 15 comes and the phone is quiet, that is not a verdict. Many coaches wait until they\'ve seen summer results.</p>' + more('two-dates-that-changed-everything')),
 ('What do we actually sign?',
  '<p>The National Letter of Intent is gone. Each school now writes its own athletics aid agreement. Before your senior signs, read it together: how much aid, for how long, and what conditions apply.</p>'
  '<p>And if your kid isn\'t signing in the fall, that\'s normal. Many players find their school in the spring or summer of senior year.</p>' + more('the-scholarship-isnt-the-prize')),
 ('Why are roster spots harder to get?',
  '<p>Two reasons. The NCAA\'s new five year clock lets current college players stay a fifth year without a redshirt. And the roster is capped. More players staying plus a hard cap means fewer open spots, and more coaches checking the transfer portal before they look at a high school senior.</p>'
  '<p>So the school list has to be wider: Division I, II, III and NAIA, built on fit, not on logos.</p>' + more('the-single-biggest-factor')),
 ('What gets a player recruited?',
  '<p>None of the rule changes touch this. Coaches still look for development over time, character, passion for the game, athletic ability and fundamentals. They don\'t make offers on rankings.</p>'
  '<p>If your player is in 9th or 10th grade, have them write to coaches themselves, every few months, about their progress. It still works.</p>' + more('the-single-biggest-factor')),
 ('Is the scholarship the goal?',
  '<p>I\'ve seen this from both sides, as a college coach at Duke and Ohio State and as the dad of three Division I golfers. Signing day is a snapshot. Development is the whole story.</p>'
  '<p>In <i>Becoming Elite</i>, Leo\'s journey ends with this line: "He realized that the scholarship was not the prize. The prize was the person he had become in the process of earning it."</p>' + more('the-scholarship-isnt-the-prize')),
]

QUESTIONS = [
 ('Can my kid play golf in college?',
  'If your kid loves the game and keeps getting better, there\'s almost always a college team for them: Division I, II, III, NAIA or junior college. The real question is whether they\'ll be good enough, and the right fit, for the schools they want.' + more('how-to-play-golf-in-college', 'Read the full guide')),
 ('How do college golf scholarships work?',
  'Schools in the House settlement now have roster limits instead of scholarship caps. They can offer a scholarship to every player on the roster, but they don\'t have to. You have to ask what is really being offered. <a ' + G + ' href="/scholarships">How golf scholarships really work &rarr;</a>'),
 ('When can college golf coaches contact my kid?',
  'For Division I, June 15 after sophomore year. Visits open August 1 before junior year. Division II coaches can communicate any time, and Division III and NAIA set their own timelines.' + more('two-dates-that-changed-everything')),
 ('The coach is interested in my kid. What does that mean?',
  'Interest is valuable. Clarity is essential. Find out if there is a real roster spot, what money is being offered, and what the path to the lineup looks like.' + more('the-coach-is-interested')),
 ('How do we set up a college visit?',
  'Let your kid send the email. Coaches notice who is driving the bus, and they want it to be the player. Build the visit around a tournament when you can, and come with questions ready.' + more('two-dates-that-changed-everything')),
 ('Does high school golf matter to college coaches?',
  'It can. A Division I coach told me he valued that my player came from a highly competitive high school team. The better question is whether your kid is using high school golf to become someone a coach wants on the team.' + more('earning-your-spot')),
 ('Can my kid accept prize money and still play college golf?',
  'NCAA eligibility and golf amateur status are not the same thing. Division I changed its prize money rule in 2026, but golf\'s own amateur rules still apply. Get answers from the school\'s compliance office and the USGA before accepting a check.' + more('prize-money-and-college-golf')),
 ('My kid isn\'t signing this fall. Are we behind?',
  'No. Many players find their school in the spring or summer of senior year. Signing day is a snapshot. Development is the whole story.' + more('the-scholarship-isnt-the-prize')),
 ('What is the biggest factor in my kid\'s golf?',
  'How you parent. It is the single biggest factor in your child\'s junior golf success.' + more('the-single-biggest-factor')),
 ('Is my kid practicing the right way?',
  'Hitting balls isn\'t practice. There is a way any practice should work, and most kids aren\'t doing it.' + more('hitting-balls-isnt-practice')),
 ('How should we pick our tournament schedule?',
  'Not by strength of field. Pick courses that fit your kid\'s game, where they can lower their scoring differential, that fit your calendar, travel and budget. About one event in five should be a stretch. Leave time to recover and train in between.' + more('stop-chasing-strong-fields', 'Read the full article')),
 ('How do we get into AJGA events?',
  'Most AJGA Opens fill through Performance Stars, and the cutoffs keep rising. Earn stars early on state and regional tours, compare your stars to last year\'s cutoffs, leave a cushion, and plan to qualify when you\'re short.' + more('stop-chasing-strong-fields', 'Read the full article')),
 ('What should I say after a round?',
  'The questions you ask after a round teach your kid what you care about. So pick them on purpose.' + more('what-you-ask-is-what-you-teach')),
]

NEXT = ('<div class="next3"><a href="/call">Book a College Coach Call<small>One call, honest answers, a written 12-month plan</small></a>'
        '<a href="/recruiting">College Recruiting<small>The recruiting process, run with me</small></a></div>')

def faq_ld(pairs):
    strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x)).replace('→', '').strip()
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in pairs]}) + '</script>'

def build(g):
    """g is gen.py's globals(). Returns the list of URLs to add to the sitemap."""
    site = g['SITE_URL']
    def page(fname, title, desc, eyebrow, h1, sub, body, pairs):
        head = g['_art_head'](title, desc, f'{site}/{fname}', faq_ld(pairs)).replace('</style>', CSS + '</style>', 1)
        out = (head +
          f'<header class="art-hero"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1 style="margin-top:12px">{h1}</h1><p>{sub}</p></div></header>\n'
          f'<section><div class="wrap"><article class="art">{body}</article>{NEXT}{g["ART_CTA"]}</div></section>\n' + g['FOOT'] + '\n</body></html>')
        open(os.path.join(g['ROOT'], fname + '.html'), 'w').write(out)
    sch = ('<p class="short">Short answer: more scholarship money is allowed in Division I golf than there used to be. But allowed is not the same as offered. The families who do this well ask clear questions and keep the school list wide. <a ' + G + ' href="/articles/how-to-get-a-college-golf-scholarship">How to get a college golf scholarship &rarr;</a></p>'
           + ''.join(f'<h2>{q}</h2>{a}' for q, a in SCHOL)
           + '<p class="note">Rules change. This page was last checked in November 2026. Always confirm how a rule applies to your child with the school\'s compliance office.</p>')
    page('scholarships', 'College Golf Scholarships: How They Really Work | Coach Brad Sparling',
         'How college golf scholarships work now: roster limits, what a coach\'s interest really means, what you sign and what to ask, from former Duke and Ohio State coach Brad Sparling.',
         'College recruiting', 'College golf scholarships: how they really work', 'By Coach Brad Sparling, former Duke and Ohio State coach', sch, SCHOL)
    qb = ''.join(f'<h2>{q}</h2><p>{a}</p>' for q, a in QUESTIONS)
    page('questions', 'Junior Golf and College Golf Recruiting Questions, Answered | Coach Brad Sparling',
         'Straight answers to the questions golf parents ask about recruiting, scholarships, coach contact, practice and parenting, from former Duke and Ohio State coach Brad Sparling.',
         'Parent questions', 'The questions golf parents ask me', 'Short answers from Coach Brad Sparling. Each one links to the full letter.', qb, QUESTIONS)
    print('search pages built: scholarships, questions')
    return [f'{site}/scholarships', f'{site}/questions']
