#!/usr/bin/env python3
"""arisolomondesign.com static site generator.

    python3 build.py            -> writes ./dist

Pure standard library. Reads the verified content in ./handoff/content and ./handoff/updates/<n>/content,
./src (CSS, JS), ./public (fonts) and the media in ./handoff/images and ./media-staging, and writes ./dist.
"""
import html, json, os, re, shutil, sys


ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
SITE = 'https://arisolomondesign.com'
INVITE = 'Invite Ari to Speak'
FOOT_CREDIT = 'Cleats produced and hand-painted by Stadium Custom Kicks artists.'
NAV = [('Work', '/work'), ('My Story', '/my-story'), ('Speaking', '/speaking'), ('Media', '/media'), ('About', '/about')]
LOGO = '/thumbs/redesign/ari-solomon-design-logo.png'
sys.path.insert(0, ROOT)
from pages import build_pages  # noqa: E402


def e(s):
    return html.escape('' if s is None else str(s), quote=True)


CONTENT = os.path.join(ROOT, 'handoff', 'content')
UPDATES = os.path.join(ROOT, 'handoff', 'updates')
# media layers, lowest first: small previews from the handoff, then this project's own files, then full-size media
MEDIA_LAYERS = [(os.path.join(ROOT, 'handoff', 'images'), ''), (os.path.join(ROOT, 'handoff', 'video'), 'videos/press'),
                (os.path.join(ROOT, 'public'), ''), (os.path.join(ROOT, 'media-staging'), '')]


def update_dirs():
    """handoff/updates/<n>/content folders, highest number first."""
    if not os.path.isdir(UPDATES):
        return []
    ns = sorted((d for d in os.listdir(UPDATES) if d.isdigit()), key=int, reverse=True)
    return [os.path.join(UPDATES, n, 'content') for n in ns]


def load(name, original=False):
    """Read a content file. The newest update that contains the file wins; original=True reads the first package."""
    places = ([] if original else update_dirs() + [os.path.dirname(d) for d in update_dirs()]) + [CONTENT]
    for d in places:
        f = os.path.join(d, name)
        if os.path.exists(f):
            with open(f, encoding='utf-8') as fh:
                return json.load(fh)
    raise FileNotFoundError(name)


def u(p):
    """content image path -> site path ('images/images/x' -> '/images/x')."""
    if not p:
        return ''
    if p.startswith('/'):
        return p
    return '/' + p[len('images/'):] if p.startswith('images/') else '/' + p


def exists(site_path):
    if not site_path:
        return False
    rel = site_path.lstrip('/')
    for base, prefix in MEDIA_LAYERS:
        if prefix and not rel.startswith(prefix + '/'):
            continue
        if os.path.exists(os.path.join(base, rel[len(prefix) + 1:] if prefix else rel)):
            return True
    return False


PHOTO_EXT = ('.jpg', '.jpeg', '.webp')
THUMB_EDGE = 900   # long edge of a tile/card preview, sharp on high-density screens


def thumb(site_path):
    """Preview of an image for tiles, cards and logos (the full-size file opens in the detail view)."""
    rel = (site_path or '').lstrip('/')
    if not rel:
        return site_path
    if os.path.exists(os.path.join(ROOT, 'handoff', 'images', rel)):
        return '/thumbs/' + rel
    if rel.lower().endswith(PHOTO_EXT) and os.path.exists(os.path.join(ROOT, 'media-staging', rel)):
        return '/thumbs/' + rel
    return site_path


def _one_thumb(job):
    src, dst = job
    try:
        from PIL import Image, ImageOps
        im = Image.open(src)
        im = ImageOps.exif_transpose(im)
        if max(im.size) > THUMB_EDGE:
            im.thumbnail((THUMB_EDGE, THUMB_EDGE), Image.LANCZOS)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if dst.lower().endswith('.webp'):
            im.save(dst, 'WEBP', quality=78, method=4)
        else:
            im.convert('RGB').save(dst, 'JPEG', quality=80, optimize=True, progressive=True)
        return 1
    except Exception:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)   # no Pillow, or an unreadable file: use the full-size photo so quality never drops
        return 0


def make_thumbs():
    """Write /thumbs/<path> for every photo, resized from the full-size file. Logos and SVGs keep the handoff preview."""
    jobs = []
    for base in ('media-staging', os.path.join('handoff', 'images')):
        top = os.path.join(ROOT, base)
        for r, _, fs in os.walk(top):
            for f in fs:
                if not f.lower().endswith(PHOTO_EXT):
                    continue
                rel = os.path.relpath(os.path.join(r, f), top)
                if rel.startswith('videos') and 'poster' not in f:
                    continue
                jobs.append((rel, os.path.join(r, f)))
    best = {}
    for rel, src in jobs:          # media-staging is listed first, so the full-size source wins
        best.setdefault(rel, src)
    todo = [(src, os.path.join(DIST, 'thumbs', rel)) for rel, src in best.items()]
    try:
        from multiprocessing import Pool
        with Pool() as pool:
            done = sum(pool.map(_one_thumb, todo, chunksize=16))
    except Exception:
        done = sum(_one_thumb(j) for j in todo)
    print('previews: %d resized, %d copied full-size' % (done, len(todo) - done))


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def em_last(text, n=1):
    """Serif headline with the last n words in light italic (the design's headline accent)."""
    w = text.split()
    if len(w) <= n + 1:
        return e(text)
    return e(' '.join(w[:-n])) + ' <em>' + e(' '.join(w[-n:])) + '</em>'


# ---------------------------------------------------------------- components

def nav(current='', over=False):
    links = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == current else '', e(t)) for t, h in NAV)
    return ('<header class="nav%s"><div class="wrap nav-in">'
            '<a class="logo" href="/" aria-label="Ari Solomon Design, home"><img src="%s" alt="Ari Solomon Design" width="260" height="180"></a>'
            '<nav class="nav-links" aria-label="Main">%s</nav>'
            '<div class="nav-right"><a class="btn btn--sm" href="/invite">%s</a>'
            '<button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button></div></div>'
            '<nav class="menu" id="menu" aria-label="Main, phone">%s<a href="/partners">Teams &amp; brands</a><a href="/contact">Contact</a></nav></header>'
            ) % (' nav--over' if over else '', LOGO, links, INVITE, links)


def footer():
    def col(title, items):
        return '<div><h2>%s</h2><ul>%s</ul></div>' % (title, ''.join(
            '<li><a href="%s"%s%s>%s</a></li>' % (h, ' class="is-gold"' if g else '', ' rel="noopener" target="_blank"' if h.startswith('http') else '', e(t)) for t, h, g in items))
    return ('<footer class="foot"><div class="wrap"><div class="foot-top">'
            '<div class="foot-brand stack" style="gap:18px"><a class="foot-logo" href="/" aria-label="Ari Solomon Design, home"><img src="%s" alt="Ari Solomon Design" loading="lazy" width="260" height="180"></a>'
            '<p class="muted" style="font-size:14px;max-width:26em">%s</p></div>%s%s%s%s</div>'
            '<div class="foot-bot"><span>&copy; 2027 Ari Solomon</span><a href="/privacy">Privacy</a><a href="/contact">Contact</a></div></div></footer>'
            ) % (LOGO, FOOT_CREDIT,
                 col('Work', [('Projects', '/work', 0), ('Gallery', '/work?view=gallery', 0), ('My Cause My Cleats', '/work/my-cause-my-cleats', 0), ('Archive', '/work/archive', 0), ('Teams & brands', '/partners', 0)]),
                 col('Speaking', [('Talks', '/speaking', 0), ('Flagship keynote', '/speaking/more-than-a-pair-of-cleats', 0), (INVITE, '/invite', 1)]),
                 col('About', [('My Story', '/my-story', 0), ('Timeline', '/my-story/timeline', 0), ('About Ari', '/about', 0), ('Media', '/media', 0), ('Companies & projects', '/ventures', 0), ('Torah', '/torah', 0)]),
                 col('Follow', [('Instagram', 'https://instagram.com/arisolomondesign', 0), ('LinkedIn', 'https://www.linkedin.com/in/arilsolomon', 0), ('YouTube', 'https://www.youtube.com/@arisolomon1419', 0)]))


def cta(heading='Bring the story to your audience.'):
    return ('<section class="sec cta"><div class="wrap stack rv"><h2 class="h2" style="max-width:16em">%s</h2>'
            '<a class="btn" href="/invite">%s</a></div></section>') % (em_last(heading, 2), INVITE)


def phead(eyebrow, h1, lede='', crumb=None, extra=''):
    c = '<a class="crumb" href="%s">&larr; %s</a>' % (crumb[1], e(crumb[0])) if crumb else ''
    return ('<section class="phead"><div class="wrap stack">%s%s<h1 class="h1" style="max-width:15em">%s</h1>%s%s</div></section>'
            ) % (c, '<div class="eyebrow">%s</div>' % e(eyebrow) if eyebrow else '', h1 if '<' in h1 else em_last(h1, 2),
                 '<p class="lede">%s</p>' % e(lede) if lede else '', extra)


def is_project(href):
    return bool(href) and href.startswith('/work/') and '/my-cause-my-cleats' not in href and href != '/work/archive'


def tile(src, alt, t='', m='', d='', c='', h='', hl='', v='', big=False, val=''):
    """A gallery tile. At rest it is the photo only. On desktop hover a short caption fades in; click opens the detail view."""
    if is_project(h) and (not hl or hl == 'See the story'):
        hl = 'See the full project'
    a = ''.join(' data-%s="%s"' % (k, e(x)) for k, x in (('t', t), ('m', m), ('d', d), ('c', c), ('h', h), ('hl', hl), ('v', v), ('val', val)) if x)
    play = '<span class="tile-play" aria-hidden="true"></span>' if v else ''
    head = t or d or alt
    cap = ''
    if head:
        cap = '<span class="cap" aria-hidden="true"><b>%s</b>%s%s</span>' % (e(head), '<small>%s</small>' % e(m) if m and t else '', '<i>See the full project &rarr;</i>' if is_project(h) else '')
    return ('<button type="button" class="tile%s" aria-label="View details: %s"%s data-full="%s"><img src="%s" alt="%s" loading="lazy" decoding="async">%s%s</button>'
            ) % (' big' if big else '', e(alt or t or 'photo'), a, e(src), e(src if big else thumb(src)), e(alt), play, cap)


def mosaic(tiles, cls='mosaic--in', rhythm=0):
    n = len(tiles)
    if rhythm:
        tiles = [t.replace('class="tile"', 'class="tile big"', 1).replace('<img src="/thumbs/', '<img src="/', 1) if i % rhythm == 0 else t for i, t in enumerate(tiles)]
    elif 'mosaic--in' in cls and 'mosaic--few' not in cls:
        # choose big tiles so the grid always closes with no holes (4 columns desktop, 2 phone)
        bigs = []
        if n == 2:
            cls += ' cols-2'
        elif n == 3:
            cls += ' cols-3'; bigs = [0]
        elif n > 3:
            b = n % 4
            bigs = [int(round(k * (n - 1) / max(b - 1, 1))) for k in range(b)] if b > 1 else ([0] if b == 1 else [])
        tiles = [t.replace('class="tile"', 'class="tile big"', 1).replace('<img src="/thumbs/', '<img src="/', 1) if i in bigs else t for i, t in enumerate(tiles)]
    return '<div class="mosaic %s" data-lb>%s</div>' % (cls, ''.join(tiles))


def yt(video_id, title='', sub=''):
    return ('<div class="vframe"><button type="button" class="vplay" data-yt="%s" data-title="%s"><i aria-hidden="true">&#9654;</i><b>%s</b><span>%s</span></button></div>'
            ) % (e(video_id), e(title), e(title), e(sub or 'Press play to load the video from YouTube'))


def hosted_video(src, poster='', label='Play video'):
    p = '<img src="%s" alt="" loading="lazy">' % e(poster) if poster and exists(poster) else ''
    return ('<div class="vframe">%s<button type="button" class="vplay" data-src="%s" data-poster="%s" aria-label="%s"><i aria-hidden="true">&#9654;</i></button></div>'
            ) % (p, e(src), e(poster), e(label))


def card(href, img, alt, meta, name, desc='', credit='', chip='', attrs='', plate='', logos=(), cls=''):
    if plate:
        pic = '<div class="card-img"><div class="card-plate"><span>%s</span></div></div>' % e(plate)
    else:
        pic = '<div class="card-img"><img src="%s" alt="%s" loading="lazy" decoding="async">%s</div>' % (e(thumb(img)), e(alt), '<span class="chip">%s</span>' % e(chip) if chip else '')
    lg = ''.join('<img src="%s" alt="%s" loading="lazy">' % (e(thumb(u(l['src']))), e(l.get('alt') or '')) for l in logos if exists(u(l['src'])))
    lg = '<div class="card-logos">%s</div>' % lg if lg else ''
    inner = ('%s<div class="stack" style="gap:6px">%s<div class="card-meta">%s</div><div class="card-name">%s</div>%s%s</div>'
             ) % (pic, lg, e(meta), e(name), '<p class="card-desc">%s</p>' % e(desc) if desc else '', '<div class="credit">%s</div>' % e(credit) if credit else '')
    k = 'card rv' + (' ' + cls if cls else '')
    if href:
        return '<a class="%s" href="%s"%s>%s</a>' % (k, e(href), attrs, inner)
    return '<div class="%s"%s>%s</div>' % (k, attrs, inner)


# ---------------------------------------------------------------- generic block flow

LINKMAP = {
    'See the deGrom story →': '/work/degrom-seaver-2020', 'My companies & projects →': '/ventures',
    'Miguel Rojas cleats →': '/work/miguel-rojas', 'My Cause My Cleats archive →': '/work/my-cause-my-cleats',
    'See the coverage →': '/media', 'See the episodes →': '/my-story/five-minute-drop',
}
ARROW_TAIL = re.compile(r'(\s*(·\s*)?[^.!?→]*→)+\s*$')


def is_label(text, nxt):
    return bool(nxt) and nxt['type'] in ('h1', 'h2', 'h3') and len(text) < 70 and not text.rstrip().endswith(('.', '→'))


def flow(blocks, lightbox_meta=''):
    """Render a list of content blocks (p, h2, h3, li, image, video, video_embed, quote, label/value, link)."""
    out, i, n = [], 0, len(blocks)

    def media_at(j):
        """Return (item, next_index) if a media item (optionally 'li' caption + image/video) starts at j."""
        if j >= n:
            return None
        b, cap = blocks[j], ''
        if b['type'] == 'li' and j + 1 < n and blocks[j + 1]['type'] in ('image', 'video'):
            cap, j, b = b['text'], j + 1, blocks[j + 1]
        if b['type'] == 'image':
            s = u(b['image'])
            return ({'src': s, 'alt': b.get('alt') or '', 'cap': cap, 'credit': b.get('photo_credit') or ''}, j + 1) if exists(s) else ('skip', j + 1)
        if b['type'] == 'video':
            return ({'src': u(b.get('poster')), 'alt': cap, 'cap': cap, 'credit': '', 'v': b['src']}, j + 1)
        return None

    while i < n:
        b = blocks[i]; t = b['type']; nxt = blocks[i + 1] if i + 1 < n else None
        m = media_at(i)
        if m:
            run = []
            while m:
                if m[0] != 'skip':
                    run.append(m[0])
                i = m[1]; m = media_at(i)
            if len(run) == 1 and not run[0].get('v'):
                r = run[0]; cap = ' '.join(x for x in (r['cap'], r['credit']) if x)
                fig = '<figure class="fig rv"><img src="%s" alt="%s" loading="lazy" decoding="async">%s</figure>' % (e(r['src']), e(r['alt']), '<figcaption class="credit">%s</figcaption>' % e(cap) if cap else '')
                if i < n and blocks[i]['type'] in ('h2', 'h3'):
                    # in the source a lone photo sits above its own heading: keep heading, text, then photo
                    j = i + 1
                    while j < n and blocks[j]['type'] == 'p' and not is_label(blocks[j]['text'], blocks[j + 1] if j + 1 < n else None):
                        j += 1
                    out.append(flow(blocks[i:j], lightbox_meta)); i = j
                out.append(fig)
            elif len(run) == 1:
                r = run[0]
                out.append('<figure class="fig rv">%s%s</figure>' % (hosted_video(r['v'], r['src'], r['cap'] or 'Play video'), '<figcaption class="credit">%s</figcaption>' % e(r['cap']) if r['cap'] else ''))
            elif run:
                out.append(mosaic([tile(r['src'], r['alt'], m=lightbox_meta, d=r['cap'] or r['alt'], c=r['credit'], v=r.get('v', '')) for r in run]))
            continue
        if t == 'p':
            tx = b['text'].strip()
            if tx in LINKMAP:
                out.append('<p><a class="tlink" href="%s">%s</a></p>' % (LINKMAP[tx], e(tx)))
            elif tx.startswith('←'):
                pass
            elif is_label(tx, nxt):
                out.append('<div class="eyebrow" style="margin-top:28px">%s</div>' % e(tx))
            else:
                tx = ARROW_TAIL.sub('', tx).strip() if '→' in tx else tx
                if tx:
                    out.append('<p>%s</p>' % e(tx))
        elif t in ('h1', 'h2'):
            out.append('<h2 class="h3" id="%s">%s</h2>' % (slug(b['text'])[:40], e(b['text'])))
        elif t == 'h3':
            out.append('<h3 class="card-name" style="margin-top:12px">%s</h3>' % e(b['text']))
        elif t == 'quote':
            if not b['text'].startswith('View '):
                out.append('<blockquote class="pull rv">%s</blockquote>' % e(b['text']))
        elif t == 'label':
            rows = ''
            while i < n and blocks[i]['type'] == 'label':
                v = blocks[i + 1]['text'] if i + 1 < n and blocks[i + 1]['type'] == 'value' else ''
                rows += '<dt>%s</dt><dd>%s</dd>' % (e(blocks[i]['text']), e(v)); i += 2
            out.append('<dl class="facts">%s</dl>' % rows); continue
        elif t == 'link':
            seen, items = set(), []
            while i < n and blocks[i]['type'] == 'link':
                if blocks[i]['url'] not in seen:
                    seen.add(blocks[i]['url'])
                    items.append('<li><a class="tlink" href="%s" rel="noopener" target="_blank">%s</a></li>' % (e(blocks[i]['url']), e(blocks[i]['text'])))
                i += 1
            out.append('<ul class="stack" style="gap:14px;align-items:flex-start">%s</ul>' % ''.join(items)); continue
        elif t == 'li':
            items = []
            while i < n and blocks[i]['type'] == 'li' and not (i + 1 < n and blocks[i + 1]['type'] in ('image', 'video')):
                items.append(blocks[i]['text']); i += 1
            if all(re.match(r'^\d\d ', x) for x in items):
                out.append('<ol class="rows">%s</ol>' % ''.join('<li style="display:flex;gap:16px;align-items:baseline"><span class="num">%s</span><span>%s</span></li>' % (x[:2], e(x[3:])) for x in items))
            else:
                out.append('<ul class="dots">%s</ul>' % ''.join('<li>%s</li>' % e(x) for x in items))
            continue
        elif t == 'video_embed':
            vid = b['embed_url'].rstrip('/').split('/')[-1]
            out.append('<figure class="fig rv">%s</figure>' % yt(vid, b.get('caption') or 'Watch the video'))
        i += 1
    return '\n'.join(out)


# ---------------------------------------------------------------- page shell

PAGES = []


def page(path, title, desc, body, current='', over=False, css=(), js=(), noindex=False):
    path = '/' + path.strip('/')
    full = SITE + (path if path != '/' else '/')
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:url" content="%s">'
            '<meta property="og:image" content="%s/redesign/ari-aj-brown-hero.jpg"><meta name="theme-color" content="#08080A">'
            '<link rel="icon" href="/logo/Ari-Solomon-On-Black.png">'
            '<link rel="preload" href="/assets/fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="stylesheet" href="/assets/site.css">%s</head>'
            ) % (e(title), e(desc), e(full), '<meta name="robots" content="noindex">' if noindex else '', e(title), e(desc), e(full), SITE,
                 ''.join('<link rel="stylesheet" href="/assets/%s">' % c for c in css))
    top = '' if over else nav(current)
    doc = ('%s<body><a class="skip" href="#main">Skip to content</a>%s<main id="main">%s</main>%s'
           '<script src="/assets/site.js" defer></script>%s</body></html>'
           ) % (head, top, body, footer(), ''.join('<script src="/assets/%s" defer></script>' % j for j in js))
    out = os.path.join(DIST, path.strip('/'), 'index.html') if path != '/404' else os.path.join(DIST, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(doc)
    if not noindex:
        PAGES.append(path)


def write(rel, text):
    out = os.path.join(DIST, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(ROOT, 'handoff', 'images'), os.path.join(DIST, 'thumbs'))   # small previews for tiles and cards
    for base, prefix in MEDIA_LAYERS:   # later layers replace earlier ones, so full-size media replaces the previews
        if os.path.isdir(base):
            shutil.copytree(base, os.path.join(DIST, prefix) if prefix else DIST, dirs_exist_ok=True)
    os.makedirs(os.path.join(DIST, 'assets'), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, 'src')):
        shutil.copy(os.path.join(ROOT, 'src', f), os.path.join(DIST, 'assets', f))
    make_thumbs()
    build_pages(sys.modules[__name__])
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % ''.join(
        '<url><loc>%s%s</loc></url>' % (SITE, p if p != '/' else '/') for p in sorted(set(PAGES))))
    write('robots.txt', 'User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    shutil.copy(os.path.join(ROOT, '_redirects'), os.path.join(DIST, '_redirects'))
    print('built %d pages -> dist/' % len(PAGES))


if __name__ == '__main__':
    main()
