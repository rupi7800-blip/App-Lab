import os, re, hashlib
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "info@example.com"  # DA SOSTITUIRE
SITE = "https://rupi7800-blip.github.io/App-Lab/"  # aggiornare se si usa un dominio proprio
NAV = [("index.html", "Home"), ("progetti.html", "Le app"), ("filosofia.html", "La nostra idea"), ("contatti.html", "Contatti")]

ICONS = {
 "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "devices": '<rect x="2.5" y="4" width="14" height="11" rx="2"/><path d="M7 19h5M9.5 15v4"/><rect x="18" y="9" width="3.5" height="9" rx="1"/>',
 "chat": '<path d="M4 5h16v11H9.5L4 20z"/><path d="M8 9.5h8M8 12.5h5"/>',
 "blocks": '<rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><path d="M17 13v8M13 17h8"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="7"/><path d="M12 2.5V5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M18.7 5.3l-1.8 1.8M7.1 16.9l-1.8 1.8"/>',
 "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 "lifebuoy": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="m5.6 5.6 3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "doc": '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14c2.8 0 4.5 1.8 4.5 4.5"/>',
 "box": '<path d="m3 8 9-5 9 5v9l-9 5-9-5z"/><path d="m3 8 9 5 9-5M12 13v9"/>',
 "bars": '<path d="M5 20V11M11 20V4M17 20v-6M3 20h18"/>',
 "bell": '<path d="M4 17h16M6 17a6 6 0 0 1 12 0M12 8V5.5M9.5 5.5h5"/>',
 "helm": '<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="8"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l2.8 2.8M16.2 16.2 19 19M19 5l-2.8 2.8M7.8 16.2 5 19"/>',
 "leaf": '<path d="M5 19C5 10 10 5 20 5c0 10-5 15-14 15"/><path d="M5 19c3-5 6-8 10-10"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
 "pulse": '<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>',
 "plus": '<circle cx="12" cy="12" r="9" stroke-dasharray="3 3"/><path d="M12 8v8M8 12h8"/>',
}

def svg(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'

def ver(path):
    return hashlib.md5(open(os.path.join(OUT, path), "rb").read()).hexdigest()[:8]

def page(fname, title, desc, body, head=None, base=False):
    items = ""
    for href, label in NAV:
        if href == "contatti.html":
            cur = ' aria-current="page"' if fname == href else ""
            items += f'<li><a class="btn" href="{href}"{cur}>Scrivici</a></li>\n'
        else:
            cur = ' aria-current="page"' if fname == href else ""
            items += f'<li><a href="{href}"{cur}>{label}</a></li>\n'
    foot = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV) + '<li><a href="privacy.html">Privacy</a></li>'
    url = SITE if fname == "index.html" else SITE + fname
    seo_tags = '<meta name="robots" content="noindex">' if base else f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="App-Lab">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/logo.png">'''
    skip_link = "" if base else '<a class="skip" href="#main">Vai al contenuto</a>\n'
    base_tag = '<base href="/App-Lab/">\n' if base else ""
    html = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{base_tag}<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.png" type="image/png" sizes="192x192">
<meta name="theme-color" content="#010c15">
{seo_tags}
<link rel="stylesheet" href="css/style.css?v={ver("css/style.css")}">
</head>
<body>
{skip_link}<header>
  <div class="wrap nav">
    <a class="logo" href="index.html" aria-label="App-Lab – Home"><img src="img/mark.png" alt="" width="36" height="36"><span class="wm">App-<span>Lab</span></span></a>
    <nav aria-label="Principale">
      <button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
      <ul id="menu">
{items}      </ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap foot">
    <span><strong>App-Lab</strong> · App che aiutano ogni giorno, a un prezzo accessibile<br>© 2026 App-Lab</span>
    <nav aria-label="Piè di pagina"><ul>{foot}</ul></nav>
  </div>
</footer>
<script src="js/main.js?v={ver("js/main.js")}"></script>
</body>
</html>
"""
    html = html.replace('<div class="ico">', '<div class="ico" aria-hidden="true">')
    html = re.sub(r'\[\[ic:(\w+)\]\]', lambda m: svg(m.group(1)), html)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)

BAND = """<section><div class="wrap"><div class="band">
<h2>Hai un’idea o una domanda?</h2>
<p>Scrivici: i suggerimenti ci aiutano a creare app sempre più utili.</p>
<a class="btn" href="contatti.html">Scrivici</a></div></div></section>"""

# ---------- APP (url=None -> "In arrivo", senza link)
PROJECTS = [
 dict(icon="helm", name="Timone", status="Disponibile", url="https://rupi7800-blip.github.io/Timone-sito/",
      text="Controllo e analisi aziendale per le imprese italiane: bilanci, indici, budget e scenari in un unico strumento.", cta="Scopri Timone"),
 dict(icon="bell", name="Maggiordomo-IA", status="In arrivo", url=None,
      text="Un assistente personale con intelligenza artificiale per le attività di ogni giorno."),
 dict(icon="leaf", name="Assistente del giardino", status="In arrivo", url=None,
      text="Giardino, orto e prato: schede, calendario delle attività, meteo e consigli, anche senza connessione."),
 dict(icon="pulse", name="Consulente del Movimento", status="In arrivo", url=None,
      text="Un consulente digitale per il movimento. Maggiori dettagli a breve."),
 dict(icon="plus", name="Prossima app", status="In definizione", url=None,
      text="Un altro strumento utile per le attività di ogni giorno. Ne parleremo presto."),
]

def project_cards(items):
    out = ""
    for pj in items:
        live = pj["url"] is not None
        tag = f'<span class="status {"live" if live else "soon"}">{pj["status"]}</span>'
        link = (f'<a class="btn" href="{pj["url"]}" target="_blank" rel="noopener">{pj["cta"]}<span aria-hidden="true"> ↗</span>'
                f'<span class="sr">, si apre in una nuova scheda</span></a>') if live else ""
        out += (f'<div class="card project{"" if live else " soon"}"><div class="pj-head"><div class="ico">[[ic:{pj["icon"]}]]</div>{tag}</div>'
                f'<h3>{pj["name"]}</h3><p>{pj["text"]}</p>{link}</div>')
    return f'<div class="projects">{out}</div>'

# ---------- HOME
page("index.html", "App-Lab – App che aiutano ogni giorno, a un prezzo accessibile a tutti",
 "App-Lab costruisce app web che aiutano nella quotidianità, semplici e utili, a un prezzo accessibile a tutti.",
 """<section class="hero"><div class="wrap hero-grid"><div>
<div class="eyebrow">Laboratorio di applicazioni web</div>
<h1>App che aiutano ogni giorno, a un prezzo accessibile a tutti.</h1>
<p class="lead">Costruiamo app che aiutano nella quotidianità: la tecnologia può semplificare alcuni lavori e farci gestire meglio il tempo, e deve essere alla portata di tutti. Per questo manteniamo un prezzo accessibile a chiunque.</p>
<div class="cta"><a class="btn" href="progetti.html">Scopri le app</a><a class="btn ghost" href="filosofia.html">La nostra idea</a></div>
<ul class="chips" aria-label="Le caratteristiche delle nostre app"><li>[[ic:tag]]Prezzo accessibile</li><li>[[ic:clock]]Più tempo per te</li><li>[[ic:users]]Alla portata di tutti</li><li>[[ic:devices]]Da telefono e computer</li></ul>
</div><img class="hero-logo" src="img/logo.webp" width="640" height="640" alt="App-Lab, laboratorio di applicazioni web" fetchpriority="high"></div></section>

<section class="alt"><div class="wrap">
<h2>Tre idee semplici</h2>
<p class="sub">Strumenti utili, facili da usare e a un prezzo che non pesa su nessuno.</p>
<div class="grid">
<div class="card"><div class="ico">[[ic:devices]]</div><h3>Semplici</h3><p>Poche funzioni, chiare, che si usano dal primo momento, dal telefono o dal computer.</p></div>
<div class="card"><div class="ico">[[ic:tag]]</div><h3>Prezzo accessibile</h3><p>Teniamo i prezzi bassi di proposito: la tecnologia utile non deve essere un lusso.</p></div>
<div class="card"><div class="ico">[[ic:users]]</div><h3>Per tutti</h3><p>Pensate per le attività di ogni giorno di chiunque, anche senza competenze informatiche.</p></div>
</div></div></section>

<section><div class="wrap split">
<div><h2>Pensate per la vita di ogni giorno</h2>
<p class="sub">Le nostre app nascono da una domanda semplice: come possiamo rendere più leggera una cosa che facciamo ogni giorno? Vogliamo darti una mano concreta, senza complicazioni.</p>
<p><a href="filosofia.html">Scopri la nostra idea →</a></p></div>
<div class="card"><div class="ico">[[ic:clock]]</div><h3>Più tempo per te</h3><p>Meno fatica nelle attività ripetitive, più tempo per ciò che conta davvero.</p></div>
</div></section>

<section class="alt"><div class="wrap">
<h2>Le nostre app</h2>
<p class="sub">Strumenti nati per semplificare le attività di ogni giorno.</p>
""" + project_cards(PROJECTS[:3]) + """
<p class="mt"><a href="progetti.html">Vedi tutte le app →</a></p>
</div></section>
""" + BAND)

# ---------- LA NOSTRA IDEA
page("filosofia.html", "La nostra idea – App-Lab",
 "La tecnologia deve essere alla portata di tutti: App-Lab costruisce app che aiutano nella quotidianità, a un prezzo accessibile a chiunque.",
 """<section class="page-head"><div class="wrap"><div class="eyebrow">La nostra idea</div>
<h1>La tecnologia deve essere alla portata di tutti</h1>
<p class="lead">Può semplificare alcuni lavori e aiutarci a gestire meglio il nostro tempo. Per questo creiamo app utili, semplici e a un prezzo accessibile.</p></div></section>

<section><div class="wrap split">
<div><h2>Perché esiste App-Lab</h2>
<p class="sub">Crediamo che gli strumenti che ci fanno risparmiare tempo non debbano essere un lusso. App-Lab nasce per creare app utili a tutti, a un prezzo che non esclude nessuno.</p></div>
<ul class="check">
<li><strong>Semplicità:</strong> poche funzioni, fatte bene, facili da usare.</li>
<li><strong>Prezzo accessibile:</strong> un costo pensato perché nessuno resti escluso.</li>
<li><strong>Utilità quotidiana:</strong> aiutano nelle attività di ogni giorno.</li>
<li><strong>Per tutti:</strong> senza bisogno di competenze informatiche.</li></ul>
</div></section>

<section class="alt"><div class="wrap split">
<div><h2>Un prezzo per tutti</h2>
<p class="sub">Costruiamo app che aiutano nella quotidianità mantenendo un prezzo accessibile a tutti.</p></div>
<div class="card"><div class="ico">[[ic:tag]]</div><h3>La tecnologia non è un lusso</h3><p>Gli strumenti che fanno risparmiare tempo devono poter essere usati da chiunque, non solo da chi può permetterseli.</p></div>
</div></section>

<section class="faq"><div class="wrap"><h2>Domande frequenti</h2><p class="sub">Le cose che ci chiedono più spesso.</p>
<details><summary>Quanto costano le app?</summary><p>Teniamo i prezzi bassi di proposito, perché la tecnologia utile deve essere alla portata di tutti. Il prezzo di ciascuna app sarà indicato quando l’app è disponibile.</p></details>
<details><summary>Devo saper usare bene il computer?</summary><p>No. Le app sono pensate per essere chiare e semplici, anche per chi non ha dimestichezza con la tecnologia.</p></details>
<details><summary>Su quali dispositivi funzionano?</summary><p>Sono applicazioni web: si aprono dal browser di telefono, tablet e computer.</p></details>
<details><summary>I miei dati sono al sicuro?</summary><p>Trattiamo i dati con attenzione e nel rispetto della normativa. Trovi i dettagli nell’<a href="privacy.html">informativa privacy</a>.</p></details>
<details><summary>Posso proporre un’idea?</summary><p>Certo: scrivici dalla pagina <a href="contatti.html">Contatti</a>. I suggerimenti ci aiutano a decidere quali app creare.</p></details>
</div></section>
""" + BAND)

# ---------- APP
page("progetti.html", "Le nostre app – App-Lab", "Le app di App-Lab: strumenti semplici per le attività di ogni giorno, a un prezzo accessibile a tutti.",
 """<section class="page-head"><div class="wrap"><div class="eyebrow">Le app</div>
<h1>Le nostre app</h1>
<p class="lead">Strumenti semplici per alleggerire le attività di ogni giorno e gestire meglio il tempo, a un prezzo accessibile a tutti. Alcune sono già disponibili, altre arriveranno presto.</p></div></section>
<section><div class="wrap">""" + project_cards(PROJECTS) + """
<p class="note mt">Le app “in arrivo” non sono ancora disponibili: i collegamenti compariranno qui quando saranno pronte.</p>
</div></section>
""" + BAND)

# ---------- CONTATTI
page("contatti.html", "Contatti – App-Lab", "Scrivi ad App-Lab: una domanda, un suggerimento o un’idea per una nuova app.",
 f"""<section class="page-head"><div class="wrap"><div class="eyebrow">Contatti</div>
<h1>Scrivici</h1>
<p class="lead">Hai una domanda, un suggerimento o un’idea per una nuova app? Raccontacela: ti rispondiamo con calma.</p></div></section>
<section><div class="wrap split">
<form id="contact" data-email="{EMAIL}">
<label>Nome<input name="nome" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Di cosa vuoi parlarci?<select name="tipo"><option>Una domanda su un’app</option><option>Un suggerimento</option><option>Un’idea per una nuova app</option><option>Altro</option></select></label>
<label>Il tuo messaggio<textarea name="messaggio" required></textarea></label>
<button class="btn" type="submit">Invia messaggio</button>
<p class="note">Si aprirà il tuo programma di posta con il messaggio già pronto. Leggi la <a href="privacy.html">informativa privacy</a>.</p>
</form>
<div class="card"><div class="ico">[[ic:chat]]</div><h3>Oppure scrivici direttamente</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>I tuoi suggerimenti ci aiutano a creare app sempre più utili.</p></div>
</div></section>""")

# ---------- PRIVACY
page("privacy.html", "Privacy – App-Lab", "Informativa sul trattamento dei dati personali di App-Lab.",
 """<section class="page-head"><div class="wrap"><h1>Informativa privacy</h1></div></section>
<section><div class="wrap prose">
<p><strong>Bozza da completare prima della pubblicazione</strong> con i dati del titolare e la verifica di un consulente.</p>
<h2>Titolare del trattamento</h2><p>[Ragione sociale, indirizzo, partita IVA, email di contatto]</p>
<h2>Dati raccolti</h2><p>Questo sito non usa cookie di profilazione. I dati che ci invii tramite il modulo di contatto (nome, email, messaggio) vengono usati solo per risponderti.</p>
<h2>Conservazione e diritti</h2><p>Conserviamo i messaggi per il tempo necessario a gestire la tua richiesta. Puoi chiedere accesso, rettifica o cancellazione scrivendoci.</p>
</div></section>""")

# 404 (base href: se si usa un dominio proprio alla radice, rimuovere base=True)
page("404.html", "Pagina non trovata – App-Lab", "Pagina non trovata.",
 '<section class="hero"><div class="wrap"><h1>Pagina non trovata</h1><p class="lead">Il link potrebbe essere errato o la pagina spostata.</p><a class="btn" href="index.html">Torna alla home</a></div></section>', base=True)

# ---------- Pagine spostate: rimandano alla nuova destinazione
MOVED = {"servizi.html": "index.html", "esempi.html": "progetti.html", "come-lavoriamo.html": "filosofia.html"}
for old, new in MOVED.items():
    with open(os.path.join(OUT, old), "w", encoding="utf-8") as f:
        f.write(f'<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>Pagina spostata – App-Lab</title>\n<meta name="robots" content="noindex">\n'
                f'<meta http-equiv="refresh" content="0; url={new}">\n<link rel="canonical" href="{SITE}{"" if new == "index.html" else new}">\n</head>\n'
                f'<body><p>Questa pagina si è spostata: <a href="{new}">vai alla nuova pagina</a>.</p></body>\n</html>\n')

pages = [h for h, _ in NAV] + ["privacy.html"]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{'' if h == 'index.html' else h}</loc></url>\n" for h in pages) + '</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
