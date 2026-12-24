#!/usr/bin/env python3
"""Erzeugt docs/index.html (EN) und docs/de.html (DE) aus einer Vorlage. Keine externen Abhängigkeiten."""
from pathlib import Path

HERE = Path(__file__).parent

T = {
    "en": {
        "file": "index.html", "ms": "en-us", "ms_alt": "Get it from Microsoft", "other": "de.html", "other_label": "Deutsch", "html_lang": "en",
        "title": "TileBastion – tower defense with switches, passages and a floating bastion",
        "desc": "TileBastion is a tower-defense roguelite for Windows PC, available in the Microsoft Store. Use a hand of tiles to build passages and give your towers a clear shot.",
        "status": "Out now · Windows PC",
        "tagline": "Tower defense with a hand of tiles.",
        "lead": "Three tiles, up to two builds before the next wave. Do you place another tower, or give the ones you have another shot at the swarm?",
        "cta_store": "View on Microsoft Store", "cta_trailer": "Watch the trailer", "film_h": "Twelve waves until dawn", "film_t": "TileBastion trailer, 26 seconds", "cta_github": "See screenshots",
        "trailer_h": "Twelve seconds, one decision",
        "trailer_p": "The same position, the same mites, two routes: on the short route they reach the heart. A blockade sends them along the southern loop through a second field of fire.",
        "features_h": "How it plays",
        "features": [
            ("Make a detour count", "When the board gives you a choice of routes, throw a switch mid-wave. A longer route is worth it if your towers can reach it.", "lever_after"),
            ("Make each move count", "Lay passages, place towers or save a tile for later. Docking a new island piece opens up fresh building space.", "dock"),
            ("Pick a relic after wave 2", "Choose a relic after the second wave. Try a different starting layout on each of the four bastions, or raise the difficulty with an oath.", "relic"),
            ("Hold until dawn", "Survive twelve night waves and take on the Mist Monarch.", "boss"),
        ],
        "puzzle_h": "Switchyard Puzzle",
        "puzzle_p": "Try the Switchyard Puzzle from the main menu. You start with 22 heartstone points. Place the last spark mast and take the direct route: you finish with 14. Force the swarm around the blockade and into a second field of fire: you finish with 18.",
        "gallery_h": "Screenshots",
        "gallery_note": "Screenshots captured in the game.",
        "facts_h": "At a glance",
        "facts": [
            ("Genre", "Tower defense, roguelite, tile placement"),
            ("Platform", "Windows PC (Microsoft Store)"),
            ("Runs", "12 night waves, 4 bastions, oaths as difficulty levels"),
            ("Also included", "Daily run, seed codes to share, Switchyard Puzzle"),
            ("Controls", "Mouse and keyboard; gamepad support is being tested"),
        ],
        "status_h": "Get the game",
        "status_p": "TileBastion is available for Windows PC in the Microsoft Store. The current price is shown on the store page.",
        "privacy_link": "Privacy", "privacy": "This page sets no cookies and loads no third-party content.",
        "made": "Made with the Godot Engine.",
        "alt": {"lever": "Switch preview mid-wave: turquoise arrows show the newly offered upper route", "lever_after": "After the switch: the mites take the longer branch past the towers",
                "combat": "Combat in wave 9", "relic": "Relic choice after wave 2", "dock": "Three docking spots for a new island piece",
                "boss": "The Mist Monarch in wave 12", "build": "Build phase with three hand tiles", "puzzle": "Switchyard Puzzle: blockade route result"},
    },
    "de": {
        "file": "de.html", "ms": "de-de", "ms_alt": "Download aus dem Microsoft Store", "other": "index.html", "other_label": "English", "html_lang": "de",
        "title": "TileBastion – Tower Defense mit Weichen, Gängen und schwebender Bastion",
        "desc": "TileBastion ist ein Tower-Defense-Roguelite für Windows-PC, erhältlich im Microsoft Store. Lege aus wenigen Plättchen Gänge und verschaffe deinen Türmen freie Schussbahn.",
        "status": "Jetzt erhältlich · Windows-PC",
        "tagline": "Tower Defense mit Plättchen auf der Hand.",
        "lead": "Drei Plättchen, bis zu zwei Bauzüge vor der nächsten Welle. Stellst du noch einen Turm auf oder lenkst du den Schwarm so, dass die vorhandenen Türme länger feuern können?",
        "cta_store": "Zum Microsoft Store", "cta_trailer": "Trailer ansehen", "film_h": "Zwölf Wellen bis zum Morgengrauen", "film_t": "Trailer zu TileBastion, 26 Sekunden", "cta_github": "Bilder ansehen",
        "trailer_h": "Zwölf Sekunden, eine Entscheidung",
        "trailer_p": "Dieselbe Stellung, dieselben Milben, zwei Wege: Auf dem kurzen Weg erreichen sie das Herz. Eine Sperre schickt sie über den Südbogen durch ein zweites Feuerfeld.",
        "features_h": "So spielt es sich",
        "features": [
            ("Wann sich ein Umweg lohnt", "Wenn eine zweite Route offensteht, kannst du die Weiche mitten in der Welle umlegen. Ein längerer Weg hilft dir, wenn er an deinen Türmen vorbeiführt.", "lever_after"),
            ("Mach aus wenigen Zügen einen Plan", "Lege Gänge, stelle Türme oder spare ein Plättchen für später. Neue Inselstücke eröffnen andere Bauplätze.", "dock"),
            ("Ein Relikt nach Welle 2", "Nach der zweiten Welle wählst du ein Relikt. Die vier Bastionen haben unterschiedliche Startkarten. Mit einem höheren Eid erhöhst du die Schwierigkeit.", "relic"),
            ("Halte bis zum Morgengrauen", "Überstehe zwölf Nachtwellen und entscheide den Kampf gegen den Nebelmonarchen.", "boss"),
        ],
        "puzzle_h": "Stellwerk-Rätsel",
        "puzzle_p": "Probiere das Stellwerk-Rätsel im Hauptmenü. Dein Herzstein startet mit 22 Punkten. Setzt du den letzten Funkenmast und lässt den Schwarm direkt durch, bleiben 14. Zwingst du ihn mit einer Sperre durch ein zweites Feuerfeld, bleiben 18.",
        "gallery_h": "Bilder aus dem Spiel",
        "gallery_note": "Die Screenshots zeigen echte Spielsituationen.",
        "facts_h": "Auf einen Blick",
        "facts": [
            ("Genre", "Tower Defense, Roguelite, Plättchenlegen"),
            ("Plattform", "Windows-PC (Microsoft Store)"),
            ("Läufe", "12 Nachtwellen, 4 Bastionen, Eide als Schwierigkeitsstufen"),
            ("Außerdem", "Tagesrunde, teilbare Seed-Codes, Stellwerk-Rätsel"),
            ("Steuerung", "Maus und Tastatur; Gamepad-Unterstützung in Erprobung"),
        ],
        "status_h": "Spiel holen",
        "status_p": "TileBastion ist für Windows-PC im Microsoft Store erhältlich. Den aktuellen Preis zeigt die Store-Seite.",
        "privacy_link": "Datenschutz", "privacy": "Diese Seite setzt keine Cookies und lädt keine Inhalte von Drittanbietern.",
        "made": "Erstellt mit der Godot Engine.",
        "alt": {"lever": "Weichenvorschau mitten in der Welle: türkise Pfeile zeigen die neu angebotene obere Route", "lever_after": "Nach dem Umlegen: Die Milben nehmen den längeren Ast an den Türmen vorbei",
                "combat": "Kampf in Welle 9", "relic": "Reliktwahl nach Welle 2", "dock": "Drei Andockplätze für ein neues Inselstück",
                "boss": "Der Nebelmonarch in Welle 12", "build": "Bauphase mit drei Handplättchen", "puzzle": "Stellwerk-Rätsel: Ergebnis mit Sperre"},
    },
}

T["fr"] = {
    "file": "fr.html", "ms": "fr-fr", "html_lang": "fr",
    "title": "TileBastion : défense de tours et pose de tuiles",
    "desc": "TileBastion est un roguelite de défense de tours pour PC Windows. Posez des tuiles pour tracer des passages et placer vos tours.",
    "status": "Disponible sur PC Windows",
    "tagline": "Un jeu de défense de tours où tout commence par une main de tuiles.",
    "lead": "Trois tuiles et jusqu’à deux actions de construction avant la prochaine vague. Allez-vous poser une tour de plus ou prolonger le passage de l’essaim à portée de celles déjà en place ?",
    "cta_store": "Voir sur le Microsoft Store", "cta_trailer": "Voir la bande-annonce", "film_h": "Douze vagues avant l’aube", "film_t": "Bande-annonce de TileBastion, 26 secondes", "cta_github": "Voir les captures",
    "trailer_h": "Douze secondes, deux itinéraires",
    "trailer_p": "Sur le trajet direct, les acariens atteignent le cœur de du bastion. Un obstacle les détourne vers la boucle sud, dans le champ de tir de vos tours.",
    "media_note": "Le clip et les captures montrent l’interface en anglais.",
    "features_h": "Comment se déroule une partie",
    "features": [
        ("Faire un détour utile", "Quand un autre trajet est possible, changez l’aiguillage pendant la vague. Le détour vaut le coup si vos tours couvrent le nouveau passage.", "lever_after"),
        ("Construire avec peu de tuiles", "Tracez un passage, posez une tour ou gardez une tuile pour plus tard. Agrandissez votre île pour gagner de la place.", "dock"),
        ("Choisir une relique après la vague 2", "Les quatre bastions ont des cartes de départ différentes. Choisissez un serment plus exigeant pour augmenter la difficulté.", "relic"),
        ("Tenir jusqu’à l’aube", "Survivez à douze vagues nocturnes et affrontez le Monarque de la brume.", "boss"),
    ],
    "puzzle_h": "Le casse-tête de l’aiguillage",
    "puzzle_p": "Dans le menu principal, essayez le casse-tête. Le cœur du bastion démarre à 22 points. En laissant l’essaim suivre le trajet direct, il en reste 14. Avec l’obstacle qui le pousse dans un second champ de tir, il en reste 18.",
    "gallery_h": "Captures du jeu", "gallery_note": "Images prises dans le jeu.",
    "facts_h": "En bref",
    "facts": [("Genre", "Défense de tours, roguelite, pose de tuiles"), ("Plateforme", "PC Windows (Microsoft Store)"),
              ("Parties", "12 vagues nocturnes, 4 bastions, serments de difficulté"), ("Inclus", "Défi quotidien, codes de partie à partager et casse-tête de l’aiguillage"),
              ("Commandes", "Souris et clavier ; prise en charge de la manette en cours de test")],
    "status_h": "Où acheter le jeu ?", "status_p": "Le prix pour PC Windows est indiqué sur la fiche du Microsoft Store.",
    "privacy_link": "Confidentialité", "legal": "Mentions légales", "privacy": "Ce site ne dépose aucun cookie.", "made": "Créé avec Godot.",
    "alt": {"lever": "Les flèches turquoise montrent un autre trajet", "lever_after": "Après le changement d’aiguillage, l’essaim fait un détour devant les tours",
            "combat": "Combat à la neuvième vague", "relic": "Choix d’une relique après la deuxième vague", "dock": "Trois points où agrandir l’île",
            "boss": "Le Monarque de la brume à la vague 12", "build": "Phase de construction avec trois tuiles", "puzzle": "Résultat du casse-tête avec l’obstacle"},
}
T["es"] = {
    "file": "es.html", "ms": "es-es", "html_lang": "es",
    "title": "TileBastion: defensa de torres con losetas",
    "desc": "TileBastion es un roguelite de defensa de torres para Windows. Coloca losetas para trazar caminos y situar tus torres.",
    "status": "Disponible para PC con Windows",
    "tagline": "Un juego de defensa de torres con una mano de losetas.",
    "lead": "Tres losetas y hasta dos acciones de construcción antes de la siguiente oleada. ¿Colocas otra torre o haces que el enjambre pase más tiempo al alcance de las que ya tienes?",
    "cta_store": "Ver en Microsoft Store", "cta_trailer": "Ver el tráiler", "film_h": "Doce oleadas hasta el amanecer", "film_t": "Tráiler de TileBastion, 26 segundos", "cta_github": "Ver capturas",
    "trailer_h": "Doce segundos, dos rutas",
    "trailer_p": "Por el camino directo, los ácaros llegan al corazón del bastión. Un bloqueo desvía al enjambre por el arco sur y lo pone al alcance de las torres.",
    "media_note": "El vídeo y las capturas muestran la interfaz en inglés.",
    "features_h": "Cómo se juega",
    "features": [
        ("Aprovecha el desvío", "Si hay otra ruta disponible, puedes cambiar el desvío en plena oleada. Merece la pena si tus torres tienen el nuevo tramo a su alcance.", "lever_after"),
        ("Construye con pocas losetas", "Traza caminos, coloca torres o guarda una loseta para más tarde. Amplía la isla para tener más espacio.", "dock"),
        ("Elige una reliquia tras la segunda oleada", "Los cuatro bastiones tienen mapas iniciales distintos. Si quieres más dificultad, elige un juramento superior.", "relic"),
        ("Aguanta hasta el amanecer", "Sobrevive a doce oleadas nocturnas y enfréntate al Monarca de la Niebla.", "boss"),
    ],
    "puzzle_h": "El rompecabezas del desvío",
    "puzzle_p": "Prueba el rompecabezas en el menú principal. El corazón del bastión empieza con 22 puntos. Si el enjambre pasa por la ruta directa, quedan 14. Si lo obligas a pasar bajo el fuego de otras torres, quedan 18.",
    "gallery_h": "Capturas del juego", "gallery_note": "Imágenes tomadas en el juego.",
    "facts_h": "Datos del juego",
    "facts": [("Género", "Defensa de torres, roguelite y colocación de losetas"), ("Plataforma", "PC con Windows (Microsoft Store)"),
              ("Partidas", "12 oleadas nocturnas, 4 bastiones y juramentos de dificultad"), ("Extras", "Reto diario, códigos de partida para compartir y rompecabezas del desvío"),
              ("Controles", "Ratón y teclado. Compatibilidad con mando en fase de pruebas.")],
    "status_h": "Dónde conseguirlo", "status_p": "Consulta el precio para Windows en la ficha de Microsoft Store.",
    "privacy_link": "Privacidad", "legal": "Aviso legal", "privacy": "Esta página no guarda cookies.", "made": "Creado con Godot.",
    "alt": {"lever": "Las flechas turquesa muestran una ruta alternativa", "lever_after": "Tras activar el desvío, el enjambre pasa delante de las torres",
            "combat": "Combate en la novena oleada", "relic": "Elección de reliquia tras la segunda oleada", "dock": "Tres puntos para ampliar la isla",
            "boss": "El Monarca de la Niebla en la oleada 12", "build": "Fase de construcción con tres losetas", "puzzle": "Resultado del rompecabezas con el bloqueo"},
}

LANG_NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "es": "Español"}


CSS = """
:root{--bg:#100f1f;--panel:#1b1933;--brass:#f4d18a;--brass2:#c9974a;--turq:#6fe3d6;--text:#e9e4f5;--muted:#a9a3c4;--line:#3a3460}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--turq)}a:focus-visible,video:focus-visible{outline:3px solid var(--turq);outline-offset:3px}img,video{max-width:100%;height:auto;display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header.top{position:absolute;top:0;left:0;right:0;z-index:5}
header.top .wrap{display:flex;justify-content:flex-end;gap:7px;flex-wrap:wrap;padding-top:16px}
header.top a{display:inline-flex;align-items:center;min-height:44px;color:var(--text);text-decoration:none;font-size:15px;background:rgba(16,15,31,.65);padding:6px 9px;border-radius:8px;border:1px solid var(--line)}
header.top a[aria-current]{background:var(--brass);color:var(--bg);border-color:var(--brass)}
.hero{position:relative;min-height:min(760px,85vh);display:flex;align-items:center;background:#100f1f url(img/hero.jpg) 70% center/cover no-repeat}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(16,15,31,.94) 0%,rgba(16,15,31,.86) 38%,rgba(16,15,31,.25) 70%,rgba(16,15,31,.1) 100%),linear-gradient(180deg,rgba(16,15,31,0) 70%,var(--bg) 100%)}
.hero .inner{max-width:620px}
@media (max-width:760px){.hero:after{background:linear-gradient(180deg,rgba(16,15,31,.55) 0%,rgba(16,15,31,.92) 55%,var(--bg) 100%)}.hero{align-items:flex-end}}
.hero .wrap{position:relative;z-index:1;padding:90px 22px 44px;width:100%}
.hero img.logo{width:min(520px,80vw);height:auto;filter:drop-shadow(0 4px 18px rgba(0,0,0,.6))}
.badge{display:inline-block;font-size:14px;letter-spacing:.04em;color:var(--bg);background:var(--turq);border-radius:999px;padding:3px 12px;font-weight:600;margin:14px 0 6px}
.tagline{color:var(--turq);font-size:19px;margin:4px 0 10px}
.lead{max-width:680px;font-size:19px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px}
.btn{display:inline-block;text-decoration:none;font-weight:600;padding:11px 20px;border-radius:10px;border:2px solid var(--brass);color:var(--bg);background:var(--brass)}
.ms img{height:52px;width:auto}
.btn.ghost{background:rgba(16,15,31,.64);color:var(--brass)}
.hero .gallery-link{display:inline-flex;align-items:center;min-height:44px;padding:4px 2px;color:var(--brass);font-size:15px;text-underline-offset:4px;margin-top:3px}
#trailer{padding-top:32px}
#trailer p{max-width:60ch;margin-bottom:24px}
section{padding:64px 0}
h2{font-family:Georgia,"Times New Roman",serif;color:var(--brass);font-size:34px;margin:0 0 14px;font-weight:600}
h3{color:var(--brass);margin:12px 0 6px;font-size:21px}
.video{border:2px solid var(--brass2);border-radius:14px;overflow:hidden;background:#000}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}@media (max-width:700px){.grid{grid-template-columns:1fr}}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.card .txt{padding:4px 18px 18px}.card p{margin:0;color:var(--muted)}
.split{display:grid;grid-template-columns:1.1fr 1fr;gap:30px;align-items:center}
.split img{border-radius:14px;border:1px solid var(--line)}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:16px}
.gallery a{display:block;border-radius:10px;overflow:hidden;border:1px solid var(--line)}
.gallery img{transition:transform .25s}.gallery a:hover img{transform:scale(1.03)}
.note{color:var(--muted);font-size:15px}
dl{display:grid;grid-template-columns:max-content 1fr;gap:8px 22px;margin:0}
dt{color:var(--brass);font-weight:600}dd{margin:0}
footer{border-top:1px solid var(--line);padding:28px 0 40px;color:var(--muted);font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center}
footer .wrap img{width:36px;height:36px;border-radius:8px}
.minh-studio{text-align:center;font-size:14px;margin-top:22px}.minh-studio a{color:var(--muted)}.minh-studio img{width:240px;max-width:80%;height:auto;margin:6px auto 8px}
@media (max-width:760px){
.split{grid-template-columns:1fr}h2{font-size:28px}.hero{min-height:0}
.hero .wrap{padding-top:100px;padding-bottom:22px}
.hero .tagline,.hero .lead{font-size:17px}
.hero .lead{max-width:42ch;margin:12px 0}
.hero .btns{display:grid;grid-template-columns:minmax(0,320px);gap:10px}
.hero .btn{text-align:center;padding:11px 12px}
#trailer{padding-top:24px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.gallery img{transition:none}}

/* Trailer-Bühne und Schleifen (film.js) */
.film{position:relative;margin:0;aspect-ratio:16/9;background:#000;overflow:hidden;border-radius:var(--film-r,12px);box-shadow:var(--film-schatten,0 24px 70px #0009)}
.film video{display:block;width:100%;height:100%;object-fit:cover;border:0;border-radius:0;box-shadow:none;aspect-ratio:auto}
.film.an video{object-fit:contain}
.film:not(.an)::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,#0000 20%,#0006 100%);pointer-events:none}
.film-start{position:absolute;inset:0;z-index:2;width:100%;height:100%;padding:0;border:0;background:none;cursor:pointer;display:grid;place-items:center}
.film-start svg{width:clamp(64px,9vw,104px);height:auto;padding:clamp(14px,2vw,24px);box-sizing:border-box;border-radius:50%;background:var(--film-farbe,#fff);fill:var(--film-pfeil,#111);box-shadow:0 10px 40px #000a,0 0 0 10px #ffffff24;transition:transform .25s}
.film-start:hover svg{transform:scale(1.08)}
.film-start:focus-visible{outline:3px solid var(--film-farbe,#fff);outline-offset:-6px}
.film.an .film-start{display:none}
.schleife{position:relative;margin:0;aspect-ratio:16/9;overflow:hidden;background:#0003}
.schleife video{display:block;width:100%;height:100%;object-fit:cover}
@media(prefers-reduced-motion:reduce){.film-start svg{transition:none}}
:root{--film-r:14px;--film-farbe:#f4d18a;--film-pfeil:#100f1f;--film-schatten:0 30px 90px #000a,0 0 0 2px var(--brass2)}
.kino{padding-bottom:36px}.kino h2{text-align:center;font-size:clamp(28px,4vw,44px);margin-bottom:26px}
.clip .video{max-width:860px}
@media (max-width:760px){.kino .wrap{padding:0;--film-r:0px}.kino h2{padding:0 22px}}
"""


def page(lang: str) -> str:
    t = T[lang]
    alt = t["alt"]
    media = lang if lang in ("de", "en") else "en"
    url = f'https://apps.microsoft.com/detail/9P6Z8G17C1JF?hl={t["ms"]}'
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{k}" href="{v["file"]}">' for k, v in T.items())
    picker = "".join(
        f'<a href="{T[k]["file"]}" lang="{k}" hreflang="{k}" aria-label="{name}"'
        + (' aria-current="page"' if k == lang else "") + f'>{k.upper()}</a>'
        for k, name in LANG_NAMES.items()
    )
    languages = {"en": "Page language", "de": "Seitensprache", "fr": "Langue de la page", "es": "Idioma de la página"}
    note = f'<p class="note">{t["media_note"]}</p>' if "media_note" in t else ""

    feats = "\n".join(
        f'<article class="card"><img src="img/{media}_{img}.jpg" alt="{alt[img]}" loading="lazy" width="1600" height="900">'
        f'<div class="txt"><h3>{h}</h3><p>{p}</p></div></article>' for h, p, img in t["features"])
    gal = "\n".join(
        f'<a href="img/{media}_{k}.jpg"><img src="img/{media}_{k}.jpg" alt="{alt[k]}" loading="lazy" width="1600" height="900"></a>'
        for k in ["lever", "lever_after", "build", "combat", "relic", "boss"])
    if "ms_alt" in t:
        ms = (f'<a class="ms" href="{url}" target="_blank" rel="noopener">'
              f'<img src="img/ms-store-{lang}.svg" alt="{t["ms_alt"]}" width="200" height="72"></a>')
    else:
        ms = f'<a class="btn" href="{url}" target="_blank" rel="noopener">{t["cta_store"]}</a>'
    facts = "\n".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in t["facts"])
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="TileBastion">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="img/hero.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="img/icon.png">
{alternates}
<style>{CSS}</style>
</head>
<body>
<header class="top"><nav class="wrap" aria-label="{languages[lang]}">{picker}</nav></header>
<main>
<section class="hero" aria-label="TileBastion">
  <div class="wrap"><div class="inner">
    <h1 style="margin:0"><img class="logo" src="img/logo.png" alt="TileBastion" width="1200" height="320"></h1>
    <span class="badge">{t['status']}</span>
    <p class="tagline">{t['tagline']}</p>
    <p class="lead">{t['lead']}</p>
    <div class="btns"><a class="btn" href="https://apps.microsoft.com/detail/9P6Z8G17C1JF?hl={t['ms']}" target="_blank" rel="noopener">{t['cta_store']}</a><a class="btn ghost" href="#trailer">{t['cta_trailer']}</a></div>
    <a class="gallery-link" href="#gallery">{t['cta_github']}</a>
  </div></div>
</section>

<section id="trailer" class="kino"><div class="wrap">
  <h2>{t['film_h']}</h2>
  <div class="film"><video data-film="video/film_{media}_{{h}}.mp4" data-poster="img/film_{media}.jpg" data-titel-de="{t['film_t']}" data-titel-en="{t['film_t']}" poster="img/film_{media}.jpg" controls playsinline preload="none"><source src="video/film_{media}_720.mp4" type="video/mp4"></video></div>
</div></section>

<section class="clip"><div class="wrap">
  <h2>{t['trailer_h']}</h2>
  <p class="lead">{t['trailer_p']}</p>
{note}
  <div class="video"><video controls preload="metadata" playsinline poster="img/poster_{media}.jpg" width="1920" height="1080"><source src="video/trailer_{media}.mp4" type="video/mp4"></video></div>
</div></section>

<section><div class="wrap">
  <h2>{t['features_h']}</h2>
  <div class="grid">
{feats}
  </div>
</div></section>

<section><div class="wrap split">
  <div><h2>{t['puzzle_h']}</h2><p>{t['puzzle_p']}</p></div>
  <img src="img/{media}_puzzle.jpg" alt="{alt['puzzle']}" loading="lazy" width="1600" height="900">
</div></section>

<section id="gallery"><div class="wrap">
  <h2>{t['gallery_h']}</h2>
  <div class="gallery">
{gal}
  </div>
  <p class="note">{t['gallery_note']}</p>
</div></section>

<section><div class="wrap split">
  <div><h2>{t['facts_h']}</h2><dl>
{facts}
  </dl></div>
  <div><h2>{t['status_h']}</h2><p>{t['status_p']}</p><div class="btns">{ms}</div></div>
</div></section>
</main>
<footer><div class="wrap">
  <img src="img/icon.png" alt="" width="36" height="36">
  <span>© 2026 Minh Nguyen Studios</span>
  <span>{t['made']}</span>
  <span>{t['privacy']}</span>
</div>
<div class="minh-studio">
<a href="https://minh.systems/" aria-label="Minh Nguyen Studios"><img src="https://minh.systems/brand/minh_studios_wortmarke_dunkel.svg" alt="Minh Nguyen Studios" width="240" height="52"></a>
<a href="https://minh.systems/impressum/">{t.get("legal", "Legal notice" if lang == "en" else "Impressum")}</a> · <a href="https://minh.systems/datenschutz/">{t['privacy_link']}</a>
</div></footer>
<script src="film.js"></script>
</body>
</html>
"""


for lang, t in T.items():
    (HERE / t["file"]).write_text(page(lang), encoding="utf-8")
    print("geschrieben", t["file"])
