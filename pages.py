"""All page templates. Called by build.py with the core module (helpers + components)."""
import json, os, re

MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def nice_date(d):
    if not d:
        return ''
    am = re.search(r'archived (\d{4}-\d{2}-\d{2})', d)
    if am:
        return 'Archived ' + nice_date(am.group(1))
    m = re.match(r'^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$', d)
    if not m:
        return d
    y, mo, da = m.groups()
    if mo and da:
        return '%s %d, %s' % (MONTHS[int(mo) - 1], int(da), y)
    return '%s %s' % (MONTHS[int(mo) - 1], y) if mo else y


def build_pages(c):
    e, u, load, page, flow, tile, mosaic, card, cta, phead = c.e, c.u, c.load, c.page, c.flow, c.tile, c.mosaic, c.card, c.cta, c.phead
    INVITE = c.INVITE

    bio = load('01_bio_about.json')
    story = load('02_my_story.json', original=True)   # only the timeline and scroll-story headings come from here
    story2 = load('02_my_story.json')
    timeline = load('03_timeline.json')['events']
    speaking = load('04_speaking.json')
    form = load('04b_invite_form.json')
    projects = load('05_projects.json')['projects']
    cases = load('06_case_studies.json')['case_studies']
    archive = load('06b_archive.json')['items']
    mcmc = load('07_mcmc.json')
    topps = load('08_topps_2026.json')
    press = load('09_press.json')['items']
    pods = load('09b_podcasts_and_shoutouts.json')
    seen = load('09c_as_seen_on_logos.json')
    videos = load('10_videos.json')['videos']
    partners = load('11_partners.json')
    ventures = load('11b_ventures.json')['ventures']
    other = load('12_other_pages.json')
    gallery = load('13_gallery_manifest.json')
    players12 = load('14_homepage_players.json')

    # ---- package 19 updates: photo credits, verified causes, card photos, contact and privacy text
    CRED = {c_['image']: c_['photo_credit'] for c_ in load('photo_credits.json')['credits'] if c_.get('photo_credit')}

    def fill_credits(o):
        if isinstance(o, dict):
            if isinstance(o.get('image'), str) and 'photo_credit' in o and not o['photo_credit'] and o['image'] in CRED:
                o['photo_credit'] = CRED[o['image']]
            if isinstance(o.get('image'), str) and 'credit' in o and not o['credit'] and o['image'] in CRED:
                o['credit'] = CRED[o['image']]
            for v in o.values():
                fill_credits(v)
        elif isinstance(o, list):
            for v in o:
                fill_credits(v)
    for data in (bio, story2, timeline, speaking, cases, archive, mcmc, topps, other, gallery, players12):
        fill_credits(data)
    fills = {f_['id']: f_['cause'] for f_ in load('07_mcmc_causes.json')['cause_fills']}
    for p_ in mcmc['pairs']:
        if not p_.get('cause') and p_['id'] in fills:
            p_['cause'] = fills[p_['id']]
    card_photos = {c_['href']: c_ for c_ in load('05_projects_card_photos.json')['cards'] if c_.get('status') == 'supplied' and c_.get('image')}
    for p_ in projects:
        cp_ = card_photos.get(p_['href'])
        if cp_ and p_['image_kind'] != 'photo':
            p_.update(image=cp_['image'], image_alt=cp_['image_alt'], image_kind='photo', _credit=cp_.get('photo_credit') or '')
    contact = load('12_contact.json')
    privacy = load('12_privacy.json')

    def txt(blocks, typ, idx=0):
        xs = [b['text'] for b in blocks if b['type'] == typ]
        return xs[idx] if len(xs) > idx else ''

    def seen_strip(cls='', link=True):
        logos = ''.join('<a href="/media" title="%s"><img src="%s" alt="%s" loading="lazy"></a>' % (e(i['name']), u(i['src']), e(i['name'])) for i in seen['items'] if c.exists(u(i['src'])))
        more = '<a class="tlink" href="/media">See all media &rarr;</a>' if link else ''
        return ('<section class="seen %s"><div class="wrap seen-in"><div class="seen-head"><div class="eyebrow">%s</div>%s</div>'
                '<div class="seen-logos">%s</div></div></section>') % (cls, e(seen['heading']), more, logos)

    def wall(items, cls=''):
        out = []
        for p in items:
            s = u(p['logo'])
            if not c.exists(s):
                continue
            img = '<img src="%s" alt="%s" loading="lazy" decoding="async">' % (c.thumb(s), e(p['name']))
            out.append('<a href="%s" title="%s">%s</a>' % (e(p['link']), e(p['name']), img) if p.get('link') else '<span title="%s">%s</span>' % (e(p['name']), img))
        return '<div class="wall %s">%s</div>' % (cls, ''.join(out))

    def vent_grid():
        return '<div class="vent">%s</div>' % ''.join(
            '<a class="rv" href="%s" rel="noopener" target="_blank"><div class="vent-logo"><img src="%s" alt="%s" loading="lazy"></div><div class="card-name" style="font-size:20px">%s</div><div class="credit" style="font-size:12px">%s</div></a>'
            % (e(v['url']), c.thumb(u(v['logo']['src'])), e(v['name']), e(v['name']), e(v['role'])) for v in ventures)

    alt_clip = next(v for v in videos if v['id'] == 'VID-MLBN-2022')

    # ------------------------------------------------------------ HOME
    H = other['home']
    quote_raw = txt(H, 'quote', 0)
    q_text = quote_raw.split('”')[0].replace('“', '').strip()
    q_attr = quote_raw.split('”')[-1].strip()
    q_head, q_tail = (q_text.rsplit(', ', 1) + [''])[:2] if 'this is the face' in q_text else (q_text, '')
    forward_raw = txt(H, 'quote', 1)
    hero = ('<section class="hero">%s<div class="hero-photo"><img src="/redesign/ari-aj-brown-hero.jpg" alt="%s" fetchpriority="high"></div><div class="hero-grad"></div>'
            '<div class="credit hero-cap">With AJ Brown of the Philadelphia Eagles, December 2023%s</div>'
            '<div class="wrap hero-body"><h1 class="hero-h hero-in">Every athlete and every brand has a story. <em>I design the pair they tell it in.</em>'
            '<img class="hero-sig" src="/redesign/brand/signature-white.svg" alt="Ari Solomon signature"></h1>'
            '<p class="hero-p hero-in d1">%s</p><div class="hero-cta hero-in d2"><a class="btn" href="/invite">%s</a><a class="tlink" href="/work">See the work &rarr;</a></div></div></section>'
            ) % (c.nav('', over=True), e(H[0]['alt']), ' · ' + e(H[0]['photo_credit']) if H[0].get('photo_credit') else '', e(txt(H, 'p', 0)), INVITE)
    onair = ('<section class="sec sec--black"><div class="wrap g65 onair"><div class="stack rv" style="gap:22px"><div class="eyebrow">Live on MLB Network</div>'
             '<blockquote class="quote-big">&ldquo;%s, <em>%s</em>&rdquo;</blockquote><div class="attr">%s</div>'
             '<a class="tlink" href="/media#watch" style="align-self:flex-start">Watch the full interview &rarr;</a></div>'
             '<figure class="clip sl"><video controls playsinline preload="none" poster="/videos/press/altcast-quote-wide-poster.jpg" src="/videos/press/altcast-quote-wide.mp4" aria-label="MLB Network Alt-Cast clip, 10 seconds"></video>'
             '<figcaption class="credit" style="margin-top:10px">Press play to hear it (10 seconds, with sound). Video: MLB Network Alt-Cast</figcaption></figure></div></section>'
             ) % (e(q_head), e(q_tail), e(q_attr))
    pl = ''.join(card(p['link'], u(p['image']), p['alt'], p['meta'], p['name'], credit=p.get('photo_credit') or '') for p in players12['items'] if c.exists(u(p['image'])))
    players_sec = ('<section class="sec"><div class="wrap stack" style="gap:40px"><div class="stack rv" style="gap:14px"><h2 class="h2">%s</h2><p class="lede">%s</p></div>'
                   '<div class="g4">%s</div><a class="tlink" href="/work" style="align-self:flex-start">All projects &rarr;</a></div></section>'
                   ) % (c.em_last(players12['heading'], 2), e(txt(H, 'p', 1)), pl)
    fmts = ''.join('<li style="display:flex;gap:16px;align-items:baseline"><span class="num">%02d</span><span class="card-name" style="font-size:20px">%s</span></li>' % (i + 1, e(f)) for i, f in enumerate(speaking['formats']))
    speak_sec = ('<section class="sec sec--paper"><div class="wrap g2"><div class="stack rv" style="gap:22px"><div class="eyebrow">Flagship keynote</div><h2 class="h2">%s</h2>'
                 '<p class="lede">%s</p><div class="hero-cta"><a class="btn btn--ink" href="/invite">%s</a><a class="tlink" href="/speaking">See all talks &rarr;</a></div></div>'
                 '<div class="stack rv" style="gap:20px"><p style="color:var(--body-l)">%s</p><ol class="rows">%s</ol></div></div></section>'
                 ) % (c.em_last('More Than a Pair of Cleats', 3), e(H[24]['text'] if H[24]['type'] == 'p' else txt(H, 'p', 3)), INVITE, e(txt(H, 'p', 4)), fmts)
    sp = next(b for b in H if b['type'] == 'image' and 'ari-portrait-holding-cleat' in b['image'])
    story_sec = ('<section class="sec"><div class="wrap g65"><figure class="fig rv"><img src="%s" alt="%s" loading="lazy" style="aspect-ratio:4/5;object-fit:cover"><figcaption class="credit">%s</figcaption></figure>'
                 '<div class="stack rv" style="gap:22px"><div class="eyebrow">My story</div><h2 class="h2">%s</h2><p class="lede">%s</p>'
                 '<blockquote class="pull">%s</blockquote><div class="credit" style="font-size:12px">%s</div>'
                 '<div class="hero-cta"><a class="tlink" href="/my-story">Read my story &rarr;</a><a class="tlink" href="/my-story/timeline">Drag through the timeline &rarr;</a></div></div></div></section>'
                 ) % (u(sp['image']), e(sp['alt']), e(sp.get('photo_credit') or ''), c.em_last('From a wiped hard drive to Major League Baseball.', 3),
                      e(txt(H, 'p', 5)), e(forward_raw.split('”')[0] + '”'), e(forward_raw.split('”')[-1].strip()))
    wall_sec = ('<section class="sec sec--black"><div class="wrap stack" style="gap:44px"><h2 class="h2 rv">%s</h2>%s'
                '<a class="tlink" href="/partners" style="align-self:flex-start">See all %d &rarr;</a></div></section>'
                ) % (c.em_last("Teams & brands I've partnered with", 2), wall(partners['items'][:24], 'wall--home'), len(partners['items']))
    vent_sec = '<section class="sec sec--tight sec--line"><div class="wrap stack" style="gap:32px"><div class="eyebrow">Companies &amp; projects</div>%s</div></section>' % vent_grid()
    page('/', 'Ari Solomon: speaker and cleat designer', bio['bio_short'], hero + seen_strip() + onair + players_sec + speak_sec + story_sec + wall_sec + vent_sec + cta(), over=True)

    # ------------------------------------------------------------ WORK (projects + gallery)
    TAGS = [('', 'All'), ('P', 'Players'), ('T', 'Teams'), ('B', 'Brands'), ('C', 'Campaigns'), ('R', 'Creative')]
    try:
        display = load('CARD_DISPLAY.json').get('cards', {})
    except FileNotFoundError:
        display = {}
    cards = {0: [], 1: [], 2: []}
    for p in projects:
        dsp = display.get(p['href'], {}); tier = dsp.get('featured_tier') or 0; lgs = dsp.get('brand_logos') or ()
        ct = list(p['card_text'])
        if len(ct) == 5:
            ct = ct[1:]
        meta, name, desc, credit = (ct + ['', '', '', ''])[:4]
        if not credit.lower().startswith(('photo', 'video')):
            credit = ''
        credit = credit or p.get('_credit') or CRED.get(p['image'], '')
        attrs = ' data-tags="%s" data-league="%s"' % (e(p['tags']), e(p['league']))
        img = u(p['image'])
        if p['image_kind'] == 'photo' and c.exists(img):
            cards[tier].append(card(p['href'], img, p['image_alt'], meta, name, desc, credit, attrs=attrs, logos=lgs, cls='card--f%d' % tier if tier else ''))
        else:
            cards[tier].append(card(p['href'], '', '', meta, name, desc, '', attrs=attrs, plate=name, logos=lgs, cls='card--f%d' % tier if tier else ''))
    leagues = [l for l in ('MLB', 'NFL', 'NBA') if any(p['league'] == l for p in projects)]
    proj_filters = ('<div class="filters"><div class="pills" role="group" aria-label="Filter projects">%s</div>'
                    '<label class="sr" for="league">League</label><select class="sel" id="league" data-league-sel><option value="">All leagues</option>%s</select>'
                    '<span class="count" data-proj-count>%d projects</span></div>'
                    ) % (''.join('<button type="button" class="pill" data-tag="%s" aria-pressed="%s">%s</button>' % (k, 'true' if not k else 'false', l) for k, l in TAGS),
                         ''.join('<option>%s</option>' % l for l in leagues), len(projects))
    CATS = [('', 'All'), ('favorites', "Ari's Favorites"), ('mcmc', 'My Cause My Cleats'), ('cleats', 'Cleats'), ('field', 'On the Field'), ('design', 'Design Sessions'), ('creative', 'Creative Designs'), ('topps', 'Topps 2026'), ('bts', 'Bats & BTS')]
    gitems = []
    pair_by_img = {p_['image']: p_ for p_ in mcmc['pairs']}
    for it in gallery['items']:
        s = u(it['image'])
        if not it.get('image_available') or not c.exists(s):
            continue
        o = {'i': s, 'a': it.get('alt') or '', 't': it.get('title') or '', 'm': it.get('meta') or '', 'c': it.get('photo_credit') or '', 'cat': it['category']}
        if it.get('link'):
            o['h'] = it['link']; o['hl'] = "See this player's pairs" if '/players/' in it['link'] else ('See the full project' if c.is_project(it['link']) else 'See more'); o['p'] = 1 if c.is_project(it['link']) else 0
        if it.get('group') == 'custom-creative-designs':
            o['g'] = 'creative'
        if it.get('team'):
            o['team'] = it['team']
        if it.get('year'):
            o['y'] = it['year']
        pr_ = pair_by_img.get(it['image'])
        if pr_:
            d_ = ' '.join(x for x in (' · '.join(x for x in (pr_.get('cause'), pr_.get('organization')) if x), 'A Stadium Custom Kicks pair.' if pr_['design_credit'] == 'Stadium Custom Kicks' else '') if x)
            if d_:
                o['d'] = d_
        elif it.get('design_credit') == 'Stadium Custom Kicks':
            o['d'] = 'A Stadium Custom Kicks pair.'
        gitems.append(o)
    c.write('assets/data/gallery.json', json.dumps(gitems, ensure_ascii=False, separators=(',', ':')))
    teams = sorted(set(i['team'] for i in gitems if i.get('team') and i['cat'] == 'mcmc'))
    years = sorted(set(i['y'] for i in gitems if i['cat'] == 'mcmc' and i.get('y')))
    n_by = {k: sum(1 for i in gitems if not k or i['cat'] == k or i.get('g') == k) for k, _ in CATS}
    CATS = [(k, l) for k, l in CATS if n_by[k]]

    def gal_controls(cats=True, only=''):
        o = '<div class="filters">'
        if cats:
            o += '<div class="pills" role="group" aria-label="Filter photos">%s</div>' % ''.join(
                '<button type="button" class="pill" data-cat="%s" aria-pressed="%s">%s<small>%d</small></button>' % (k, 'true' if not k else 'false', e(l), n_by[k]) for k, l in CATS)
        oa = ' data-only="mcmc" hidden' if only else ''
        o += ('<label class="sr" for="g-team">Team</label><select class="sel" id="g-team" data-key="team"%s><option value="">All teams</option>%s</select>'
              '<label class="sr" for="g-year">Year</label><select class="sel" id="g-year" data-key="year"%s><option value="">All years</option>%s</select>'
              '<label class="sr" for="g-q">Search photos</label><input class="search" id="g-q" type="search" placeholder="Search a player or team" data-search>'
              ) % (oa, ''.join('<option>%s</option>' % e(t) for t in teams), oa, ''.join('<option>%s</option>' % y for y in years))
        return o + '</div>'

    gal = ('<div data-gallery="/assets/data/gallery.json" data-lazy="1" data-mixed="1"><div class="wrap stack" style="gap:14px;padding-bottom:28px">%s<p class="count" data-count aria-live="polite">Loading photos&hellip;</p></div>'
           '<div class="mosaic" data-lb></div><div class="more"><button type="button" class="btn" data-more hidden>Load more photos</button></div></div>') % gal_controls(True, 'mcmc')
    switch = ('<div class="pills" role="group" aria-label="View"><button type="button" class="pill" data-show="projects" aria-pressed="true">Projects</button>'
              '<button type="button" class="pill" data-show="gallery" aria-pressed="false">Gallery</button></div>')
    work_body = ('<div data-work>%s<div data-view="projects"><section class="wrap stack" style="gap:36px;padding-bottom:var(--sec)">%s%s'
                 '<div class="hero-cta"><a class="tlink" href="/work/my-cause-my-cleats">My Cause My Cleats &rarr;</a><a class="tlink" href="/work/archive">The Archive &rarr;</a></div></section></div>'
                 '<div data-view="gallery" hidden>%s</div></div>'
                 ) % (phead('Work', 'Stories you can wear <em>on the field.</em>', 'Cleats, campaigns and team projects I designed. Open a project for the story, or switch to the gallery to see everything.', extra=switch),
                      proj_filters, ''.join('<div class="pgrid pgrid--%d" data-pgrid>%s</div>' % (t, ''.join(cards[t])) for t in (1, 2, 0) if cards[t]), gal)
    page('/work', 'Work: Ari Solomon', 'Custom cleat designs, team projects and campaigns by Ari Solomon.', work_body + cta(), current='/work')

    # ------------------------------------------------------------ CASE STUDIES
    order = [p['href'] for p in projects if p['href'].startswith('/work/') and '/my-cause' not in p['href'] and p['href'] != '/work/archive']

    def case_page(cs):
        B = [b for b in cs['blocks']]
        h1i = next(i for i, b in enumerate(B) if b['type'] == 'h1')
        eyebrow = B[h1i - 1]['text'] if h1i > 0 and B[h1i - 1]['type'] == 'p' else ''
        lede = B[h1i + 1]['text'] if h1i + 1 < len(B) and B[h1i + 1]['type'] == 'p' else ''
        rest = B[h1i + (2 if lede else 1):]
        lead = ''
        if rest and rest[0]['type'] == 'image' and not (len(rest) > 1 and rest[1]['type'] == 'image') and c.exists(u(rest[0]['image'])):
            b = rest.pop(0)
            lead = '<div class="wrap"><figure class="fig lead-fig rv"><img src="%s" alt="%s">%s</figure></div>' % (u(b['image']), e(b.get('alt') or ''), '<figcaption class="credit">%s</figcaption>' % e(b['photo_credit']) if b.get('photo_credit') else '')
        shown = set(b['url'] for b in rest if b['type'] == 'link')
        extra = [l for l in cs.get('external_links', []) if l['url'] not in shown]
        seen_u, links = set(), ''
        for l in extra:
            if l['url'] in seen_u:
                continue
            seen_u.add(l['url']); links += '<a href="%s" rel="noopener" target="_blank">%s</a>' % (e(l['url']), e(l['text']))
        route = cs['route']
        nxt = ''
        if route in order:
            n = order[(order.index(route) + 1) % len(order)]
            np_ = next(p for p in projects if p['href'] == n); ct = np_['card_text'][1:] if len(np_['card_text']) == 5 else np_['card_text']
            nxt = '<div class="side" style="margin-top:28px"><h2>Next project</h2><a href="%s">%s &rarr;</a></div>' % (n, e(ct[1]))
        side = '<aside>%s%s</aside>' % ('<div class="side"><h2>Sources &amp; links</h2>%s</div>' % links if links else '', nxt)
        body = (phead(eyebrow, e(B[h1i]['text']), lede, crumb=('All work', '/work')) + lead +
                '<section class="sec sec--tight"><div class="wrap g21"><div class="prose" style="max-width:none">%s</div>%s</div></section>' % (flow(rest, eyebrow), side) + cta())
        page(route, '%s: Ari Solomon' % B[h1i]['text'], lede or B[h1i]['text'], body, current='/work')

    for cs in cases:
        if cs['slug'] != 'topps-2026':
            case_page(cs)

    # ------------------------------------------------------------ TOPPS 2026
    tt, names = [], []
    for p in topps['players']:
        meta = ' · '.join(x for x in (p.get('team'), '#%s' % p['number'] if p.get('number') is not None else '') if x)
        names.append('<li style="display:flex;justify-content:space-between;gap:12px"><span>%s</span><span class="dim" style="font-size:13px;text-align:right">%s</span></li>' % (e(p['name']), e(p.get('team') or '')))
        for im in ([p['image']] if p.get('image') else []) + p.get('additional_images', []):
            s = u(im['image'])
            if c.exists(s):
                tt.append(tile(s, im.get('alt') or p['name'], t=p['name'], m=meta, d=im.get('alt') or '', c=im.get('photo_credit') or ''))
    body = (phead(topps['eyebrow'], e(topps['heading']), topps['intro'], crumb=('All work', '/work')) + mosaic(tt, 'mosaic--5', rhythm=11) +
            '<section class="sec"><div class="wrap stack" style="gap:28px"><h2 class="h2">The <em>players</em></h2><p class="lede">%s</p><ul class="rows namecols">%s</ul></div></section>' % (e(topps['list_intro']), ''.join(names)) + cta())
    page('/work/topps-2026', 'Topps × Stadium Custom Kicks 2026: Ari Solomon', topps['intro'], body, current='/work')

    # ------------------------------------------------------------ ARCHIVE
    A = other['archive']
    sports = []
    for a in archive:
        if a['sport'] not in sports:
            sports.append(a['sport'])
    ac = []
    for a in archive:
        img = u(a.get('image') or a.get('poster'))
        meta = ' · '.join(x for x in (a.get('sport'), a.get('team'), a.get('year')) if x)
        attrs = ' data-val="%s"' % e(a['sport'])
        if a.get('video') and c.exists(img):
            pic = tile(img, a['title'], t=a['title'], m=meta, d=a.get('summary') or '', c=a.get('credit') or '', v=a['video'], h=a.get('href') or '')
            ac.append('<div class="card rv"%s><div class="card-img">%s</div><div class="stack" style="gap:6px"><div class="card-meta">%s</div><div class="card-name">%s</div><p class="card-desc">%s</p><div class="credit">%s</div></div></div>'
                      % (attrs, pic, e(meta), e(a['title']), e(a.get('summary') or ''), e(a.get('credit') or '')))
        elif c.exists(img):
            ac.append(card(a.get('href') or '', img, a['title'], meta, a['title'], a.get('summary') or '', a.get('credit') or '', attrs=attrs))
        else:
            ac.append(card(a.get('href') or '', '', '', meta, a['title'], a.get('summary') or '', '', attrs=attrs, plate=a.get('athlete') or a['title']))
    pills = '<div class="pills" role="group" aria-label="Filter by sport"><button type="button" class="pill" data-pick="" aria-pressed="true">All</button>%s</div>' % ''.join(
        '<button type="button" class="pill" data-pick="%s" aria-pressed="false">%s</button>' % (e(s), e(s)) for s in sports)
    body = (phead('Work · Archive', e(txt(A, 'h1')), txt(A, 'p'), crumb=('All work', '/work')) +
            '<section class="wrap stack" data-filter-group data-lb style="gap:36px;padding-bottom:var(--sec)"><div class="filters">%s</div><div class="g3">%s</div></section>' % (pills, ''.join(ac)) + cta())
    page('/work/archive', 'The Archive: Ari Solomon', txt(A, 'p'), body, current='/work')

    # ------------------------------------------------------------ MY CAUSE MY CLEATS
    pairs = mcmc['pairs']
    short = lambda t: t.split()[-1]

    def pair_tile(p, link=True):
        cause = ' · '.join(x for x in (p.get('cause'), p.get('organization')) if x)
        d = ' '.join(x for x in (cause, 'A Stadium Custom Kicks pair.' if p['design_credit'] == 'Stadium Custom Kicks' else '') if x)
        return tile(u(p['image']), p['alt'], t=p['player'], m='%s · %s' % (p['team'], p['year']), d=d, c=p.get('photo_credit') or '',
                    h=p['player_page'] if link else '', hl='More from %s' % p['player'] if link else '', val=str(p['year']))

    mitems = []
    for p in pairs:
        s = u(p['image'])
        if not c.exists(s):
            continue
        cause = ' · '.join(x for x in (p.get('cause'), p.get('organization')) if x)
        o = {'i': s, 'a': p['alt'], 't': p['player'], 'm': '%s · %s' % (p['team'], p['year']), 'c': p.get('photo_credit') or '', 'team': p['team'], 'y': str(p['year']),
             'h': p['player_page'], 'hl': 'More from %s' % p['player']}
        d = ' '.join(x for x in (cause, 'A Stadium Custom Kicks pair.' if p['design_credit'] == 'Stadium Custom Kicks' else '') if x)
        if d:
            o['d'] = d
        mitems.append(o)
    c.write('assets/data/mcmc.json', json.dumps(mitems, ensure_ascii=False, separators=(',', ':')))
    teams_m = sorted(mcmc['teams'], key=lambda t: -t['photos'])
    years_m = sorted(set(str(p['year']) for p in pairs))
    cnt = mcmc['counts']
    team_rows = ''.join('<a href="%s" class="teamrow"><span class="card-name">%s</span><span class="dim" style="font-size:13px">%d photos · %s</span><span class="arrow" aria-hidden="true">&rarr;</span></a>'
                        % (t['team_page'], e(t['team']), t['photos'], '%d to %d' % (t['years'][0], t['years'][-1]) if len(t['years']) > 1 else t['years'][0]) for t in teams_m)
    hub_ctrl = ('<div class="filters"><label class="sr" for="m-team">Team</label><select class="sel" id="m-team" data-key="team"><option value="">All teams</option>%s</select>'
                '<label class="sr" for="m-year">Year</label><select class="sel" id="m-year" data-key="year"><option value="">All years</option>%s</select>'
                '<label class="sr" for="m-q">Search</label><input class="search" id="m-q" type="search" placeholder="Search a player, cause or charity" data-search></div>'
                ) % (''.join('<option>%s</option>' % e(t['team']) for t in teams_m), ''.join('<option>%s</option>' % y for y in years_m))
    hub_lede = 'Every December, NFL players wear cleats for causes that matter to them. %d confirmed pairs across %d NFL teams, %s to %s. Tap any photo for the player, the cause and the photo credit.' % (
        cnt['confirmed_unique_pairs'], cnt['teams'], years_m[0], years_m[-1])
    body = (phead('My Cause. My Cleats.', 'When the cause <em>is the design.</em>', hub_lede, crumb=('All work', '/work')) +
            '<div data-gallery="/assets/data/mcmc.json"><div class="wrap stack" style="gap:14px;padding-bottom:28px">%s<p class="count" data-count aria-live="polite">Loading photos&hellip;</p></div>'
            '<div class="mosaic mosaic--5 mosaic--3m" data-lb></div><div class="more"><button type="button" class="btn" data-more hidden>Load more photos</button></div></div>' % hub_ctrl +
            '<section class="sec sec--tight"><div class="wrap stack" style="gap:24px"><h2 class="h2">By <em>team</em></h2><div class="teamrows">%s</div></div></section>' % team_rows + cta())
    page('/work/my-cause-my-cleats', 'My Cause My Cleats: Ari Solomon', '%d confirmed My Cause My Cleats pairs across %d NFL teams.' % (cnt['confirmed_unique_pairs'], cnt['teams']), body, current='/work')

    by_player = {}
    for p in pairs:
        if c.exists(u(p['image'])):
            by_player.setdefault(p['player_slug'], []).append(p)
    for t in mcmc['teams']:
        tp = [p for p in pairs if p['team_slug'] == t['team_slug'] and c.exists(u(p['image']))]
        tp.sort(key=lambda p: (-p['year'], p['player']))
        ys = sorted(set(p['year'] for p in tp), reverse=True)
        pills = ''
        if len(ys) > 1:
            pills = '<div class="filters"><div class="pills" role="group" aria-label="Filter by year"><button type="button" class="pill" data-pick="" aria-pressed="true">All years</button>%s</div></div>' % ''.join(
                '<button type="button" class="pill" data-pick="%d" aria-pressed="false">%d</button>' % (y, y) for y in ys)
        plist = sorted(set((p['player'], p['player_page']) for p in tp))
        side = ''
        if t['team_slug'] == 'tampa-bay-buccaneers' and mcmc.get('bucs_2022_sideline_photos'):
            st = [tile(u(s['image']), s['alt'], m='%s · %s' % (s['team'], s['year']), d=s['caption'], c=s.get('photo_credit') or '') for s in mcmc['bucs_2022_sideline_photos'] if c.exists(u(s['image']))]
            side = '<section class="sec sec--tight"><div class="wrap stack" style="gap:20px"><h2 class="h3">On the sideline, 2022</h2><p class="muted">%s</p></div><div style="margin-top:24px">%s</div></section>' % (e(mcmc['bucs_2022_sideline_photos'][0]['caption']), mosaic(st, 'mosaic--5 mosaic--3m'))
        body = (phead('My Cause My Cleats · %s' % (' to '.join(str(y) for y in (t['years'][0], t['years'][-1])) if len(t['years']) > 1 else t['years'][0]), e(t['team']),
                      '%d photos, %d confirmed pairs. Tap any photo for the player, the cause and the photo credit.' % (len(tp), t['confirmed_pairs']), crumb=('My Cause My Cleats', '/work/my-cause-my-cleats')) +
                '<div data-filter-group><div class="wrap" style="padding-bottom:28px">%s</div>%s</div>' % (pills, mosaic([pair_tile(p) for p in tp], 'mosaic--5 mosaic--3m')) + side +
                '<section class="sec sec--tight"><div class="wrap stack" style="gap:24px"><h2 class="h3">Players</h2><ul class="namecols plain">%s</ul></div></section>' % ''.join('<li><a href="%s">%s</a></li>' % (h, e(n)) for n, h in plist) + cta())
        page(t['team_page'], '%s · My Cause My Cleats: Ari Solomon' % t['team'], 'My Cause My Cleats pairs for the %s.' % t['team'], body, current='/work')
    for sl, ps in by_player.items():
        ps.sort(key=lambda p: -p['year'])
        p0 = ps[0]
        tm = []
        for p in ps:
            if (p['team'], p['team_page']) not in tm:
                tm.append((p['team'], p['team_page']))
        rows = ''
        for p in ps:
            cause = ' · '.join(x for x in (p.get('cause'), p.get('organization')) if x)
            if cause and cause not in rows:
                rows += '<dt>%d</dt><dd>%s</dd>' % (p['year'], e(cause))
        body = (phead('My Cause My Cleats · %s' % ' · '.join(sorted(set(str(p['year']) for p in ps))), e(p0['player']), '', crumb=(tm[0][0], tm[0][1]),
                      extra='<dl class="facts" style="max-width:40em">%s</dl>' % rows if rows else '') +
                '<div class="wrap" style="padding-bottom:var(--sec)">%s</div>' % mosaic([pair_tile(p, link=False) for p in ps], 'mosaic--in mosaic--few few-%d' % len(ps) if len(ps) < 4 else 'mosaic--in') + cta())
        page(p0['player_page'], '%s · My Cause My Cleats: Ari Solomon' % p0['player'], "%s's My Cause My Cleats pairs, %s." % (p0['player'], p0['team']), body, current='/work')

    # ------------------------------------------------------------ MY STORY
    MS = story2['my_story']
    chapters = MS['chapters']
    # package 19 dropped the opening paragraph of chapter 02 (it held an inline link); restore the verified package 18 text
    lost = next((b_['text'] for b_ in story['my_story'] if b_['type'] == 'p' and b_['text'].startswith('When COVID hit')), '')
    lost = re.sub(r'\s*See the episodes\s*→\s*$', '', lost)
    for ch_ in chapters:
        if ch_['id'] == 'five-minute-drop' and lost and not any(x.startswith('When COVID hit') for x in ch_['paragraphs']):
            ch_['paragraphs'].insert(0, lost)
    hero_p = MS['hero']['photos'][0]
    chap_nav = ''.join('<li><a href="#%s"><span class="num" style="font-size:15px;min-width:2em">%s</span>%s</a></li>' % (ch['id'], ch['number'], e(ch['title'].split(':')[0] if len(ch['title']) > 28 else ch['title'])) for ch in chapters)

    def ph_tile(p, meta=''):
        return tile(u(p['image']), p.get('alt') or '', m=meta, d=p.get('caption') or p.get('alt') or '', c=p.get('photo_credit') or '')

    def cap_of(p):
        cap, cr = p.get('caption') or '', p.get('photo_credit') or ''
        return cap if (not cr or cr.replace('Photo: ', '') in cap) else ' '.join(x for x in (cap, cr) if x)

    def photos_html(ph, meta):
        ph = [p for p in ph if c.exists(u(p['image']))]
        if not ph:
            return ''
        if len(ph) == 1:
            p = ph[0]
            if '/logos' in p['image']:
                return '<img src="%s" alt="%s" loading="lazy" style="height:96px;width:auto;align-self:flex-start">' % (u(p['image']), e(p.get('alt') or ''))
            return '<figure class="fig rv" style="max-width:520px"><img src="%s" alt="%s" loading="lazy" decoding="async"><figcaption class="credit">%s</figcaption></figure>' % (u(p['image']), e(p.get('alt') or ''), e(cap_of(p)))
        return mosaic([ph_tile(p, meta) for p in ph], 'mosaic--in')

    def link_row(links):
        out = []
        for l in links:
            url = '/invite' if l['url'] == '/book' else l['url']
            if l['label'] == INVITE:
                out.insert(0, '<a class="btn" href="/invite">%s</a>' % INVITE)
            else:
                lab = l['label'].rstrip(' →')
                out.append('<a class="tlink" href="%s">%s &rarr;</a>' % (e(url), e(lab)))
        return '<div class="hero-cta">%s</div>' % ''.join(out) if out else ''

    def chapter(ch):
        out = []
        link_labels = ' '.join(l['label'] for l in ch.get('links', []))
        for ptx in ch.get('paragraphs', []):
            if ptx.strip() and ptx.strip() != link_labels.strip():
                out.append('<p>%s</p>' % e(ptx))
        for f in ch.get('facts', []):
            if f.get('quote'):
                out.append('<div class="stack rv" style="gap:12px"><div class="eyebrow">%s</div><blockquote class="pull">%s</blockquote><div class="credit" style="font-size:12px">%s</div></div>' % (e(f.get('label') or ''), e(f['quote']), e(f.get('source') or '')))
            elif f.get('text'):
                out.append('<div class="stack rv note" style="gap:8px"><div class="eyebrow">%s</div><p style="color:var(--paper)">%s</p></div>' % (e(f.get('label') or ''), e(f['text'])))
        out.append(photos_html(ch.get('photos', []), ch['when']))
        rel = ch.get('related')
        if rel:
            out.append('<h3 class="card-name" style="margin-top:8px">%s</h3><p>%s</p>' % (e(rel['title']), e(rel['text'])))
        if ch.get('ventures'):
            out.append(vent_grid().replace('class="vent"', 'class="vent vent--3"'))
        for it in ch.get('moments', []):
            when = it['when']
            if it.get('badge') and when.endswith(it['badge']):
                when = when[:-len(it['badge'])].strip()
            out.append('<article class="moment rv"><div class="eyebrow">%s%s</div><h3 class="h3">%s</h3><p>%s</p>%s%s</article>' % (
                e(when), ' <span class="badge">%s</span>' % e(it['badge']) if it.get('badge') else '', e(it['title']), e(it['text']),
                photos_html(it.get('photos', []), when).replace('class="mosaic mosaic--in', 'class="mosaic mosaic--in') if len(it.get('photos', [])) != 1 else
                '<div class="mosaic mosaic--in mosaic--one" data-lb>%s</div>' % ph_tile(it['photos'][0], when), link_row(it.get('links', []))))
        links = [l for l in ch.get('links', []) if not (ch.get('ventures') and l['label'] in [v['role'] for v in ch['ventures']])]
        out.append(link_row(links))
        return ('<section class="chapter" id="%s"><div class="eyebrow"><span class="num" style="font-size:18px">%s</span> &nbsp;%s</div><h2 class="h2">%s</h2><div class="prose">%s</div></section>'
                ) % (ch['id'], ch['number'], e(ch['when']), e(ch['title']), '\n'.join(x for x in out if x))

    body = ('<section class="phead"><div class="wrap g65"><div class="stack" style="gap:20px"><div class="eyebrow">%s</div><h1 class="h1">%s</h1><p class="lede">%s</p>'
            '<div class="hero-cta"><a class="tlink" href="/my-story/timeline">Drag through the timeline &rarr;</a><a class="tlink" href="/my-story/scroll">Open the scroll story &rarr;</a></div></div>'
            '<figure class="fig"><img src="%s" alt="%s" style="aspect-ratio:4/5;object-fit:cover;max-height:560px;width:100%%"><figcaption class="credit">%s</figcaption></figure></div></section>'
            '<div class="wrap story-layout"><nav class="story-nav" aria-label="Chapters"><ol>%s</ol></nav><div class="story-main">%s</div></div>'
            ) % (e(MS['hero']['eyebrow']), c.em_last(MS['hero']['heading'], 2), e(MS['hero']['lede']), u(hero_p['image']), e(hero_p['alt']), e(cap_of(hero_p) + (' ' + hero_p['photo_credit'] if hero_p.get('photo_credit') and hero_p['photo_credit'] not in cap_of(hero_p) else '')), chap_nav, ''.join(chapter(ch) for ch in chapters))
    page('/my-story', 'My Story: Ari Solomon', MS['hero']['lede'], body + cta(), current='/my-story')

    # timeline (drag) + scroll story, both from 03_timeline.json with date labels exactly as verified
    moments = []
    for ev in timeline:
        per = ev['period']
        m = {'year': per, 'big': per if re.match(r'^\d{4}$', per) else ('Start' if per.startswith('Before') else per), 'date': ev['date_label'], 'type': ev['type'],
             'title': ev['title'], 'text': ev['text'], 'linkLabel': ev.get('link_label') or '', 'href': ev.get('link') or ''}
        s = u(ev.get('image'))
        if s and c.exists(s):
            m.update({'img': s, 'alt': ev.get('image_alt') or '', 'credit': ev.get('photo_credit') or ''})
            if '/logos' in s or s.endswith('.svg'):
                m['fit'] = 'contain'
        moments.append(m)
    types = []
    for m in moments:
        if m['type'] not in types:
            types.append(m['type'])
    plural = {'Milestone': 'Milestones', 'Project': 'Projects', 'Press': 'Press', 'Company': 'Companies'}
    m0 = moments[0]
    tl = ('<div class="tlx"><div class="tlx-wrap"><header class="tlx-head"><div class="tlx-eyebrow">My Story · Timeline</div><h1 class="tlx-h1">%s</h1>'
          '<p class="tlx-intro">Drag the gold dot along the line, or press play, and watch the story unfold one moment at a time.</p>'
          '<div class="tlx-ctrl"><button type="button" class="tlx-btn tlx-playbtn" aria-pressed="false"><i aria-hidden="true" style="font-style:normal;font-size:11px">&#9654;</i><span>Play the story</span></button>'
          '<span role="group" aria-label="Show only" style="display:contents"><button type="button" class="tlx-pill" data-type="" aria-pressed="true">All</button>%s</span></div>'
          '<div style="display:flex;flex-wrap:wrap;gap:10px 28px"><a class="tlx-alt" href="/my-story/scroll">Prefer to scroll? Open the scroll story &rarr;</a><a class="tlx-alt" href="/my-story">My Story, chapter by chapter &rarr;</a></div></header>'
          '<div class="tlx-axis"><div class="tlx-years" aria-hidden="true"></div><div class="tlx-track"><div class="tlx-line"></div><div class="tlx-fill"></div>'
          '<input class="tlx-range" type="range" min="0" max="%d" step="1" value="0" aria-label="Move through the story"></div><div class="tlx-chip" aria-hidden="true"></div></div>'
          '<div class="tlx-film"><div class="tlx-film-row"></div></div>'
          '<div class="tlx-stage" aria-live="polite"><div class="tlx-ghost" aria-hidden="true"></div><div class="tlx-copy"><div class="tlx-meta"><span class="tlx-type"></span><span class="tlx-count"></span></div>'
          '<h2 class="tlx-title">%s</h2><p class="tlx-text">%s</p><a class="tlx-link" href="%s">%s &rarr;</a></div>'
          '<figure class="tlx-fig"><div class="tlx-media"></div><figcaption class="tlx-credit"></figcaption></figure></div>'
          '<div class="tlx-nav"><button type="button" class="tlx-step tlx-step-prev"><span class="tlx-arrow" aria-hidden="true">&larr;</span><span><small></small><b></b></span></button>'
          '<button type="button" class="tlx-step tlx-step-next"><span><small></small><b></b></span><span class="tlx-arrow" aria-hidden="true">&rarr;</span></button></div></div>'
          '<script type="application/json" id="tlx-data">%s</script></div>'
          ) % (e(txt(story['timeline'], 'h1')), ''.join('<button type="button" class="tlx-pill" data-type="%s" aria-pressed="false">%s</button>' % (t, plural.get(t, t)) for t in types),
               len(moments) - 1, e(m0['title']), e(m0['text']), e(m0['href']), e(m0['linkLabel']), json.dumps(moments, ensure_ascii=False).replace('</', '<\\/'))
    page('/my-story/timeline', 'Timeline: Ari Solomon', 'Drag through the verified milestones of Ari Solomon\'s story.', tl + cta(), current='/my-story', css=['_tlx.css'], js=['_tlx.js'])

    groups = []
    for i, m in enumerate(moments):
        if not groups or groups[-1][0] != m['big']:
            groups.append((m['big'], []))
        groups[-1][1].append((i, m))
    ss = ''
    for big, ms in groups:
        arts = ''
        for i, m in ms:
            link = '<a class="ssx-link" href="%s">%s &rarr;</a>' % (e(m['href']), e(m['linkLabel'])) if m['href'] else ''
            fig = ''
            if m.get('img'):
                fig = '<div class="ssx-body ssx-side"><figure class="ssx-fig"><div class="ssx-media"><img src="%s" alt="%s" loading="lazy"%s></div><figcaption>%s</figcaption></figure></div>' % (
                    m['img'], e(m['alt']), ' class="is-contain"' if m.get('fit') else '', e(m.get('credit') or ''))
            arts += ('<article class="ssx-item%s" id="moment-%d"><span class="ssx-node" aria-hidden="true"></span><div class="ssx-copy"><div class="ssx-meta">%s <span class="ssx-type">%s</span></div>'
                     '<h2 class="ssx-title"><button type="button" class="ssx-toggle" aria-expanded="true">%s</button></h2><div class="ssx-body"><p>%s</p>%s</div></div>%s</article>'
                     ) % ('' if fig else ' is-text', i + 1, e(m['date']), e(m['type']), e(m['title']), e(m['text']), link, fig)
        ss += '<section class="ssx-group"><div class="ssx-year" aria-hidden="true">%s</div><div class="ssx-items">%s</div></section>' % (e(big), arts)
    sc = ('<div class="ssx"><div class="ssx-wrap"><header class="ssx-head"><div class="ssx-eyebrow">My Story · Scroll story</div><h1 class="ssx-h1">%s</h1>'
          '<p class="ssx-intro">Scroll, and the gold dot travels the line with you. Each moment arrives as you reach it.</p>'
          '<div style="display:flex;flex-wrap:wrap;gap:10px 28px"><a class="ssx-alt" href="/my-story/timeline">Prefer to drag? Open the timeline &rarr;</a><a class="ssx-alt" href="/my-story">My Story, chapter by chapter &rarr;</a></div></header>'
          '<div class="ssx-story"><div class="ssx-rail" aria-hidden="true"><div class="ssx-runner"><div class="ssx-fill"></div><div class="ssx-dot"></div></div></div>%s</div></div></div>'
          ) % (e(txt(story['scroll'], 'h1')), ss)
    page('/my-story/scroll', 'Scroll story: Ari Solomon', 'Scroll through the verified milestones of Ari Solomon\'s story.', sc + cta(), current='/my-story', css=['_ssx.css'], js=['_ssx.js'])

    F = story2['five_minute_drop']
    eps = ''.join('<li class="ep"><span class="num">%02d</span><span class="card-name" style="font-size:19px">%s</span>%s</li>' % (
        x['number'], e(x['guest'] or 'Guest not identified'), '<a class="tlink" href="%s" rel="noopener" target="_blank">Instagram &#8599;</a>' % e(x['url']) if x.get('url') else '<span></span>') for x in F['episodes'])
    body = phead(F['eyebrow'], 'The <em>5-Minute Drop.</em>', F['intro'], crumb=('My Story', '/my-story')) + '<section class="wrap" style="padding-bottom:var(--sec)"><ol class="rows eps">%s</ol></section>' % eps + cta()
    page('/my-story/five-minute-drop', 'The 5-Minute Drop: Ari Solomon', F['intro'], body, current='/my-story')

    # ------------------------------------------------------------ SPEAKING
    SP = speaking['speaking_page']
    flag = speaking['talks'][0]
    sp_hero = ('<section class="hero hero--speak">%s<div class="hero-photo"><img src="%s" alt="%s" fetchpriority="high"></div><div class="hero-grad"></div>'
               '<div class="wrap hero-body"><div class="eyebrow hero-in">Speaking</div><h1 class="hero-h hero-in">%s</h1><p class="hero-p hero-in d1">%s</p>'
               '<div class="hero-cta hero-in d2"><a class="btn" href="/invite">%s</a></div></div></section>'
               ) % (c.nav('/speaking', over=True), u(SP[0]['image']), e(SP[0]['alt']), 'Every pair has a story. <em>Bring it to your room.</em>', e(txt(SP, 'p', 0)), INVITE)
    takes = ''.join('<li style="display:flex;gap:16px;align-items:baseline"><span class="num">%02d</span><span class="card-name" style="font-size:20px">%s</span></li>' % (i + 1, e(t)) for i, t in enumerate(flag['takeaways']))
    keynote = ('<section class="sec sec--paper"><div class="wrap g2"><div class="stack rv" style="gap:22px"><div class="eyebrow">Flagship keynote · %s</div><h2 class="h2">%s</h2><p class="lede">%s</p>'
               '<div class="hero-cta"><a class="btn btn--ink" href="/speaking/more-than-a-pair-of-cleats">See the keynote</a></div></div><ol class="rows rv">%s</ol></div></section>'
               ) % (e(flag['length'].replace('-', ' to ')), c.em_last(flag['title'], 3), e(txt(SP, 'p', 1)), takes)
    talks = ''.join('<div class="talk rv"><span class="num">%02d</span><h3 class="h3">%s</h3><p class="dim" style="font-size:13px">For %s</p></div>' % (i + 2, e(t['title']), e(', '.join(t['audiences']))) for i, t in enumerate(speaking['talks'][1:]))
    more = ('<section class="sec"><div class="wrap stack" style="gap:40px"><h2 class="h2 rv">More keynotes <em>&amp; sessions</em></h2><div class="g2 talks">%s</div>'
            '<div class="stack" style="gap:14px"><div class="eyebrow">Formats</div><div class="pills">%s</div></div></div></section>'
            ) % (talks, ''.join('<span class="pill" style="cursor:default">%s</span>' % e(f) for f in speaking['formats']))
    embeds = [b for b in SP if b['type'] == 'video_embed']
    vt = {v['youtube_id']: v for v in videos if v.get('youtube_id')}
    onair2 = ('<section class="sec sec--black"><div class="wrap stack" style="gap:36px"><h2 class="h2 rv">On air and <em>in conversation</em></h2>'
              '<figure class="clip"><video controls playsinline preload="none" poster="/videos/press/altcast-quote-wide-poster.jpg" src="/videos/press/altcast-quote-wide.mp4"></video><figcaption class="credit" style="margin-top:10px">&ldquo;%s&rdquo; %s</figcaption></figure>'
              '<div class="g2">%s</div></div></section>'
              ) % (e(alt_clip['quote']), e(alt_clip['quote_attribution']),
                   ''.join('<div>%s</div>' % c.yt(b['embed_url'].split('/')[-1], vt.get(b['embed_url'].split('/')[-1], {}).get('title', 'Watch'), vt.get(b['embed_url'].split('/')[-1], {}).get('network', '')) for b in embeds))
    intro = ('<section class="sec"><div class="wrap g21"><div class="stack rv" style="gap:20px"><div class="eyebrow">For your host</div><h2 class="h2">Stage <em>introduction</em></h2>'
             '<p id="intro-text" class="lede" style="max-width:none;color:var(--paper)">%s</p></div><div><button type="button" class="pill" data-copy="#intro-text">Copy introduction</button></div></div></section>') % e(bio['speaker_intro'])
    page('/speaking', 'Speaking: Ari Solomon', txt(SP, 'p', 0), sp_hero + keynote + more + onair2 + intro + cta(), current='/speaking', over=True)

    K = speaking['flagship_keynote_page']
    kp = [b['text'] for b in K if b['type'] == 'p']
    kli = [b['text'] for b in K if b['type'] == 'li']
    body = (phead(kp[0], 'More than <em>a pair of cleats.</em>', kp[2], crumb=('Speaking', '/speaking'), extra='<div class="hero-cta"><a class="btn" href="/invite">%s</a></div>' % INVITE) +
            '<section class="sec sec--paper"><div class="wrap g2"><h2 class="h2 rv">What audiences <em>take away</em></h2><ol class="rows rv">%s</ol></div></section>' % ''.join(
                '<li style="display:flex;gap:16px;align-items:baseline"><span class="num">%s</span><span class="card-name" style="font-size:20px">%s</span></li>' % (x[:2], e(x[3:])) for x in kli if re.match(r'^\d\d ', x)) +
            '<section class="sec sec--black" id="watch"><div class="wrap stack" style="gap:20px"><div class="eyebrow">%s</div>%s<a class="tlink" href="%s" rel="noopener" target="_blank" style="align-self:flex-start">Original broadcast on YouTube &#8599;</a></div></section>' % (
                e(alt_clip['quote_attribution']), c.hosted_video(alt_clip['self_hosted_src'], u(alt_clip['poster']), 'Play the MLB Network Alt-Cast interview'), e(alt_clip['watch_url'])) +
            '<section class="sec"><div class="wrap g2"><div class="stack rv" style="gap:20px"><h2 class="h2">Built <em>for</em></h2><div class="prose"><ul class="dots">%s</ul></div></div>'
            '<div class="stack rv" style="gap:20px"><h2 class="h2">Also available <em>as</em></h2><div class="pills">%s</div></div></div></section>' % (
                ''.join('<li>%s</li>' % e(x) for x in kli if not re.match(r'^\d\d ', x)), ''.join('<span class="pill" style="cursor:default">%s</span>' % e(f) for f in speaking['formats'][1:])) +
            intro + cta())
    page('/speaking/more-than-a-pair-of-cleats', 'More Than a Pair of Cleats: Ari Solomon', kp[2], body, current='/speaking')

    # ------------------------------------------------------------ INVITE + CONTACT
    def field(f):
        lab = e(f['label']); req = ' required' if f.get('required') else ''; nm = e(f['name'])
        if f.get('element') == 'select':
            opts = ''.join('<option%s>%s</option>' % (' value=""' if i == 0 and o.lower().startswith(('choose', 'select')) else '', e(o)) for i, o in enumerate(f['options']))
            return '<label>%s<select name="%s"%s>%s</select></label>' % (lab, nm, req, opts)
        if f.get('element') == 'textarea':
            return '<label class="full">%s<textarea name="%s"%s></textarea></label>' % (lab, nm, req)
        ac = {'name': 'name', 'email': 'email', 'organization': 'organization'}.get(f['name'], 'off')
        return '<label>%s<input type="%s" name="%s" autocomplete="%s"%s></label>' % (lab, e(f.get('type') or 'text'), nm, ac, req)

    IV = [b['text'] for b in speaking['invite_page'] if b['type'] == 'p']
    fields = ''.join(field(f) for f in form['fields'] if f.get('type') != 'hidden' and 'leave blank' not in (f.get('label') or '').lower())
    inv = ('<section class="sec sec--paper"><div class="wrap g2"><div class="stack" style="gap:22px"><div class="eyebrow">Speaking inquiry</div><h1 class="h1">Invite Ari <em>to Speak.</em></h1>'
           '<p class="lede">%s</p><p style="color:var(--body-l)">%s</p><p class="credit" style="font-size:13px;color:var(--body-l)">%s</p></div>'
           '<form class="form" name="%s" method="POST" action="/invite/thanks" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="%s">'
           '<p class="hp"><label>Leave this empty <input name="bot-field"></label></p>%s'
           '<p class="full credit" style="font-size:13px;color:var(--body-l)">%s Your details are used only to reply to this request. <a href="/privacy">Privacy</a></p>'
           '<div class="full"><button class="btn btn--ink" type="submit">Send request</button></div></form></div></section>'
           ) % (e(IV[0]), e(IV[1]), e(IV[2]), e(form['form_name']), e(form['form_name']), fields, e(IV[3]))
    page('/invite', 'Invite Ari to Speak', IV[0], inv, current='')
    thanks = '<section class="sec"><div class="wrap stack" style="gap:24px;min-height:40vh;justify-content:center"><h1 class="h1">Thank <em>you.</em></h1><p class="lede">%s</p><a class="tlink" href="/" style="align-self:flex-start">Back to the home page &rarr;</a></div></section>'
    page('/invite/thanks', 'Thank you: Ari Solomon', 'Request received.', thanks % e(IV[-1].replace('Thank you. ', '')), noindex=True)
    con = ('<section class="sec sec--paper"><div class="wrap g2"><div class="stack" style="gap:22px"><div class="eyebrow">Contact</div><h1 class="h1">%s</h1>'
           '<p class="lede">%s</p><a class="btn btn--ink" href="/invite" style="align-self:flex-start">%s</a><p style="color:var(--body-l)">%s</p></div>'
           '<form class="form" name="contact" method="POST" action="/contact/thanks" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="contact">'
           '<p class="hp"><label>Leave this empty <input name="bot-field"></label></p>'
           '<label>Name *<input type="text" name="name" autocomplete="name" required></label><label>Email *<input type="email" name="email" autocomplete="email" required></label>'
           '<label class="full">Topic<input type="text" name="topic"></label><label class="full">Message *<textarea name="message" required></textarea></label>'
           '<p class="full credit" style="font-size:13px;color:var(--body-l)">* Required. Your details are used only to reply to this message. <a href="/privacy">Privacy</a></p>'
           '<div class="full"><button class="btn btn--ink" type="submit">Send message</button></div></form></div></section>') % (c.em_last(contact['heading'], 1), e(contact['paragraphs'][0]), e(contact['invite_link']['label']), e(contact['paragraphs'][1]))
    page('/contact', 'Contact: Ari Solomon', 'Send Ari Solomon a message.', con)
    page('/contact/thanks', 'Thank you: Ari Solomon', 'Message received.', thanks % "We'll be in touch soon.", noindex=True)

    # ------------------------------------------------------------ MEDIA
    M = other['media']
    rows = ''
    for p in press:
        lg = u(p.get('outlet_logo'))
        logo = '<div class="press-logo"><img src="%s" alt="%s" loading="lazy"></div>' % (c.thumb(lg), e(p['outlet'])) if c.exists(lg) else '<div class="press-out">%s</div>' % e(p['outlet'])
        inner = '%s<div class="press-h">%s</div><div class="press-d">%s</div><span class="arrow" aria-hidden="true">%s</span>' % (logo, e(p['headline']), e(nice_date(p.get('date')) + ('' if p.get('url') else ' · Print')), '&#8599;' if p.get('url') else '')
        rows += ('<li><a class="press-row" href="%s" rel="noopener" target="_blank">%s</a></li>' % (e(p['url']), inner)) if p.get('url') else '<li><div class="press-row">%s</div></li>' % inner
    pod_rows = ''
    for p in pods['podcasts']:
        lg = p.get('logo', {}).get('src') or ''
        logo = '<div class="press-logo" style="height:34px"><img src="%s" alt="%s" loading="lazy"></div>' % (c.thumb(lg), e(p['show'])) if c.exists(lg) else '<div class="press-out">%s</div>' % e(p['show'])
        links = ''.join('<a class="tlink" href="%s" rel="noopener" target="_blank">%s &#8599;</a>' % (e(h), l) for h, l in ((p.get('url'), 'Watch'), (p.get('listen_url'), 'Listen')) if h)
        pod_rows += '<li class="pod">%s<div class="stack" style="gap:6px"><div class="press-h">%s</div><p class="muted" style="font-size:14px">%s</p><div class="press-d">%s · %s</div></div><div class="hero-cta" style="gap:10px 20px">%s</div></li>' % (
            logo, e(p['title']), e(p.get('description') or ''), e(p['show']), e(nice_date(p.get('date'))), links)
    watch = ''
    for v in sorted(videos, key=lambda v: v.get('prominence', 9)):
        if v.get('self_hosted_src'):
            fr = c.hosted_video(v['self_hosted_src'], u(v.get('poster')), 'Play: ' + v['title'])
        else:
            fr = c.yt(v['youtube_id'], v['title'], v.get('network') or '')
        watch += '<div class="stack rv" style="gap:10px">%s<div class="card-meta">%s · %s</div>%s</div>' % (fr, e(v.get('network') or ''), e(nice_date(v.get('date'))), '<div class="card-name" style="font-size:19px">%s</div>' % e(v['title']) if v.get('self_hosted_src') else '')
    shouts = ''.join('<li class="pod"><div class="press-out">%s</div><div class="stack" style="gap:6px"><div class="press-h">%s</div><div class="press-d">%s · %s</div></div><a class="tlink" href="%s" rel="noopener" target="_blank">View post &#8599;</a></li>'
                     % (e(s['who']), e(s['text']), e(s['handle']), e(s['date']), e(s['url'])) for s in pods['shoutouts'])
    bios = ''.join('<div class="stack rv" style="gap:12px"><div class="eyebrow">%s</div><p id="bio-%d" class="muted">%s</p><div><button type="button" class="pill" data-copy="#bio-%d">Copy</button></div></div>' % (l, i, e(t), i)
                   for i, (l, t) in enumerate((('Short bio', bio['bio_short']), ('Medium bio', bio['bio_medium']), ('Speaker introduction', bio['speaker_intro']))))
    body = (phead('Media', 'In <em>the press.</em>', txt(M, 'p', 0)) + seen_strip(link=False) +
            '<section class="sec"><div class="wrap stack" style="gap:28px"><div class="stack rv" style="gap:12px"><h2 class="h2">Press</h2><p class="lede">%s</p></div><ol class="rows">%s</ol></div></section>' % (e(txt(M, 'p', 1)), rows) +
            '<section class="sec sec--black"><div class="wrap stack" style="gap:28px"><h2 class="h2 rv">Podcasts</h2><ol class="rows">%s</ol></div></section>' % pod_rows +
            '<section class="sec" id="watch"><div class="wrap stack" style="gap:36px"><h2 class="h2 rv">Watch <em>Ari</em></h2><div class="g2 one">%s</div></div></section>' % watch +
            '<section class="sec sec--black"><div class="wrap stack" style="gap:28px"><h2 class="h2 rv">Posted by players <em>&amp; teams</em></h2><ol class="rows">%s</ol></div></section>' % shouts +
            '<section class="sec" id="press-kit"><div class="wrap stack" style="gap:36px"><h2 class="h2 rv">Approved <em>biographies</em></h2><div class="g3 one">%s</div></div></section>' % bios + cta())
    page('/media', 'Media & press: Ari Solomon', txt(M, 'p', 0), body, current='/media')

    # ------------------------------------------------------------ ABOUT
    AB = bio['about_page_as_published']
    cut = next((i for i, b in enumerate(AB) if b['type'] == 'h2'), len(AB))
    top, rest = AB[:cut], AB[cut:]
    portrait = next(b for b in top if b['type'] == 'image')
    facts = flow([b for b in top if b['type'] in ('label', 'value')])
    paras = [b for b in top if b['type'] == 'p'][1:]
    lead_fig = [b for b in top if b['type'] == 'image'][1:]
    end = next((i for i, b in enumerate(rest) if b['type'] == 'h2' and b['text'] in ('Companies & projects', 'Milestones')), len(rest))
    body = (phead('About', c.em_last(txt(AB, 'h1'), 3), txt(AB, 'p', 0)) +
            '<section class="wrap g65" style="padding-bottom:var(--sec);align-items:start"><figure class="fig"><img src="%s" alt="%s" style="aspect-ratio:4/5;object-fit:cover;width:100%%"><figcaption class="credit">%s</figcaption></figure>'
            '<div class="stack" style="gap:28px">%s<div class="prose">%s</div></div></section>' % (u(portrait['image']), e(portrait['alt']), e(portrait.get('photo_credit') or ''), facts, flow(paras + lead_fig)) +
            '<section class="sec sec--black"><div class="wrap prose about-flow" style="max-width:calc(1200px + var(--px)*2)">%s</div></section>' % flow(rest[:end], 'About') +
            '<section class="sec sec--tight"><div class="wrap stack" style="gap:32px"><div class="eyebrow">Companies &amp; projects</div>%s<div class="hero-cta"><a class="tlink" href="/my-story/timeline">Milestones: drag through the timeline &rarr;</a><a class="tlink" href="/ventures">My companies &amp; projects &rarr;</a></div></div></section>' % vent_grid() + cta())
    page('/about', 'About Ari Solomon', txt(AB, 'p', 0), body, current='/about')

    # ------------------------------------------------------------ PARTNERS, VENTURES, TORAH, PROCESS, PRIVACY, 404
    P = other['partners']
    body = phead('Partners', c.em_last("Teams & brands I've partnered with", 2), txt(P, 'p')) + '<section class="sec sec--black" style="padding-top:clamp(40px,5vw,72px)"><div class="wrap">%s</div></section>' % wall(partners['items']) + cta()
    page('/partners', "Teams & brands I've partnered with: Ari Solomon", txt(P, 'p'), body)

    vr = ''.join('<li class="ventrow rv"><div class="vent-logo"><img src="%s" alt="%s" loading="lazy"></div><div class="stack" style="gap:6px"><h2 class="h3">%s</h2><div class="card-meta">%s</div><p class="muted">%s</p></div>'
                 '<a class="tlink" href="%s" rel="noopener" target="_blank">Visit %s &#8599;</a></li>' % (c.thumb(u(v['logo']['src'])), e(v['name']), e(v['name']), e(v['role']), e(v['summary']), e(v['url']), e(re.sub(r'^https?://(www\.)?', '', v['url']).rstrip('/'))) for v in ventures)
    page('/ventures', 'My companies & projects: Ari Solomon', 'The companies and projects Ari Solomon works on.',
         phead('Ari Solomon', 'My companies <em>&amp; projects</em>', '') + '<section class="wrap" style="padding-bottom:var(--sec)"><ul class="rows">%s</ul></section>' % vr + cta())

    T = other['torah']
    tp = [b['text'] for b in T if b['type'] == 'p']
    body = (phead(tp[0], 'One minute <em>a day.</em>', re.sub(r'\s+', ' ', tp[1]), extra='<a class="tlink" href="https://oneminutehalacha.org" rel="noopener" target="_blank" style="align-self:flex-start">oneminutehalacha.org &#8599;</a>') +
            '<section class="sec sec--paper"><div class="wrap g2"><div class="stack" style="gap:18px"><h2 class="h2">Latest <em>shiurim</em></h2><p class="lede">%s</p>'
            '<a class="tlink" href="https://oneminutehalacha.org" rel="noopener" target="_blank" style="align-self:flex-start">Listen on oneminutehalacha.org &#8599;</a></div><div class="stack" style="gap:28px">%s</div></div></section>'
            ) % (e(re.sub(r'\s+', ' ', tp[3])), ''.join('<figure class="fig">%s</figure>' % c.yt(b['embed_url'].split('/')[-1], (b.get('caption') or '').split(' · ')[0], ' · '.join((b.get('caption') or '').split(' · ')[1:])) for b in T if b['type'] == 'video_embed'))
    page('/torah', 'Torah · One Minute Halacha: Ari Solomon', re.sub(r'\s+', ' ', tp[1]), body + cta())

    PR = other['process']
    pp = [b['text'] for b in PR if b['type'] == 'p']
    steps = ''
    names = ['The story', 'Research', 'Concept sketches', 'Digital design', 'Approval and hand-painting', 'Game day and beyond']
    for b in [b for b in PR if b['type'] == 'li']:
        num, restt = b['text'][:2], b['text'][3:]
        nm = next((n for n in names if restt.startswith(n)), '')
        steps += '<li style="display:flex;gap:16px;align-items:baseline"><span class="num">%s</span><div class="stack" style="gap:4px"><span class="card-name" style="font-size:20px">%s</span><span class="muted">%s</span></div></li>' % (num, e(nm or restt), e(restt[len(nm):].strip()) if nm else '')
    emb = next(b for b in PR if b['type'] == 'video_embed')
    body = (phead(pp[0], 'I start with the athlete, <em>not the shoe.</em>', re.sub(r'\s+', ' ', pp[1])) +
            '<section class="wrap g2" style="padding-bottom:var(--sec);align-items:start"><ol class="rows">%s</ol><figure class="fig">%s</figure></section>' % (steps, c.yt(emb['embed_url'].split('/')[-1], (emb.get('caption') or '').split(' · ')[0], 'Stadium Custom Kicks on YouTube')) + cta())
    page('/process', 'From concept to kickoff: Ari Solomon', re.sub(r'\s+', ' ', pp[1]), body)

    PRIV = [(b_['type'], b_['text']) for b_ in privacy['blocks']]
    page('/privacy', 'Privacy: Ari Solomon', 'How this site handles the information you send.',
         phead('Privacy', 'Privacy', '') + '<section class="wrap" style="padding-bottom:var(--sec)"><div class="prose">%s</div></section>' % flow([{'type': t, 'text': x} for t, x in PRIV]))
    page('/404', 'Page not found: Ari Solomon', 'This page could not be found.',
         '<section class="sec"><div class="wrap stack" style="gap:24px;min-height:44vh;justify-content:center"><div class="eyebrow">404</div><h1 class="h1">This page <em>is not here.</em></h1>'
         '<div class="hero-cta"><a class="btn" href="/">Back to the home page</a><a class="tlink" href="/work">See the work &rarr;</a></div></div></section>', noindex=True)
