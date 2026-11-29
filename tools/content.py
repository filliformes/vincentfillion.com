# -*- coding: utf-8 -*-
"""All site content, bilingual. Edit this file, then run: python tools/build.py

Every user-facing string is either a plain string (same in both languages)
or a dict {"fr": ..., "en": ...}.
"""

SITE = {
    "name": "Vincent Fillion",
    "url": "https://vincentfillion.com",
    "email": "vfillion.av@gmail.com",
    "github": "filliformes",
    "social": [
        ("Instagram", "https://www.instagram.com/vfsonore"),
        ("Facebook", "https://www.facebook.com/vincent.fillion/"),
        ("GitHub", "https://github.com/filliformes"),
    ],
}

# ---------------------------------------------------------------- pages / nav
# key -> slug per language, nav label, section number
PAGES = [
    # key        fr slug        en slug        label fr        label en      nav
    ("home",      "index",      "index",       "accueil",      "home",       False),
    ("projects",  "projets",    "projects",    "projets",      "projects",   True),
    ("music",     "musique",    "music",       "musique",      "music",      True),
    ("studio",    "studio",     "studio",      "studio",       "studio",     True),
    ("lab",       "labo",       "lab",         "labo",         "lab",        True),
    ("about",     "bio",        "about",       "bio",          "about",      True),
    ("contact",   "contact",    "contact",     "contact",      "contact",    True),
    ("octocosme", "octocosme",  "octocosme",   "octocosm[e]",  "octocosm[e]", False),
]

UI = {
    "skip": {"fr": "Aller au contenu", "en": "Skip to content"},
    "menu": {"fr": "menu", "en": "menu"},
    "close": {"fr": "fermer", "en": "close"},
    "footer_note": {"fr": "Fait main à Montréal, sans Wix.", "en": "Handmade in Montréal, no Wix."},
    "listen": {"fr": "écouter", "en": "listen"},
    "back_projects": {"fr": "projets", "en": "projects"},
    "on_github": {"fr": "ouvrir sur GitHub", "en": "open on GitHub"},
    "selected": {"fr": "projets choisis", "en": "selected work"},
    "all_projects": {"fr": "tous les projets", "en": "all projects"},
    "others": {"fr": "autres projets", "en": "other projects"},
    "shown": {"fr": "diffusion", "en": "shown"},
    "press": {"fr": "presse et liens", "en": "press and links"},
    "credits": {"fr": "crédits", "en": "credits"},
    "copy": {"fr": "copier", "en": "copy"},
    "copied": {"fr": "copié", "en": "copied"},
}

META_DESC = {
    "fr": "Vincent Fillion, artiste audiovisuel et artiste-luthier à Montréal : musique, mixage, matriçage, VJ et développement créatif.",
    "en": "Vincent Fillion, audiovisual artist and instrument builder in Montréal: music, mixing, mastering, VJ and creative development.",
}

# ------------------------------------------------------------------ home page
HOME = {
    "title": {"fr": "Vincent Fillion", "en": "Vincent Fillion"},
    "statement": {
        "fr": "Vincent Fillion est un artiste pluridisciplinaire basé à Montréal. Membre des groupes Le Winston Band, possibles et pas de signal, il conçoit aussi des instruments et effets audiovisuels sous le nom de Filliformes.",
        "en": "Vincent Fillion is a multidisciplinary artist based in Montréal. A member of Le Winston Band, possibles and pas de signal, he also designs audiovisual instruments and effects under the name Filliformes.",
    },
    "featured": ["octocosme", "tumultes", "ensemble", "corollaire"],
    "now_title": {"fr": "actualités", "en": "news"},
    "now": [
        ("11.2026", {"fr": "Palinopsia v1.3.4, mon instrument visuel joué en OSC.", "en": "Palinopsia v1.3.4, my OSC-played visual instrument."}, "https://github.com/filliformes/palinopsia"),
        ("2026", {"fr": "<i>Attention, c'est chaud !</i> de Le Winston Band, en nomination à l'ADISQ.", "en": "<i>Attention, c'est chaud !</i> by Le Winston Band, nominated at the ADISQ."}, "https://lewinstonband.bandcamp.com/album/attention-cest-chaud"),
        ("08.2026", {"fr": "PLEUREUSES, Maison culturelle Armand-Vaillancourt (AN IN 5) : mixage, matriçage et mapping vidéo.", "en": "PLEUREUSES, Maison culturelle Armand-Vaillancourt (AN IN 5): mixing, mastering and video mapping."}, "https://www.culturebsl.ca/pleureuses-une-exposition-dart-et-darchitecture-sur-la-documentation-et-la-disparition-du-patrimoine-bati-au-quebec/"),
        ("10.2025", {"fr": "<i>Jamais dire jamais</i>, Théâtre Aux Écuries : compositeur sonore.", "en": "<i>Jamais dire jamais</i>, Théâtre Aux Écuries: sound composer."}, "https://auxecuries.com/evenements/jamais-dire-jamais/"),
    ],
}

# --------------------------------------------------------------- projects
# image keys refer to assets/media/<key>.webp (and <key>-sm.webp)
# "shown": where it was presented (one line each). Source: CV + dossier de presse 2026.
PROJECTS = [
    {
        "id": "impressions", "title": "IMPRESSION[S]", "year": {"fr": "en cours", "en": "ongoing"}, "img": None,
        "format": {"fr": "recherche-création, maîtrise (UdeM)", "en": "research-creation, master's (UdeM)"},
        "text": {"fr": "Installation performative : trois instruments (RES, PHASMA, ESSAIM) s'écoutent sur un réseau fermé, autour d'un cercle de rétroprojection. Le public n'en perçoit que des impressions. Lumière et projection : Palinopsia. Œuvre finale de ma maîtrise en composition et création sonore (dir. Myriam Boucher), performance publique en avril 2027.",
                 "en": "A performative installation: three instruments (RES, PHASMA, ESSAIM) listen to each other on a closed network, around a rear-projection circle. The audience only gets impressions of it. Light and projection: Palinopsia. Final work of my master's in composition and sound creation (supervised by Myriam Boucher), public performance in April 2027."},
        "link": "https://github.com/filliformes/impressions",
    },
    {
        "id": "pleureuses", "title": "PLEUREUSES", "year": "2026", "img": None,
        "format": {"fr": "exposition d'art et d'architecture, mixage, matriçage et mapping vidéo", "en": "art and architecture exhibition, mixing, mastering and video mapping"},
        "text": {"fr": "Les <i>Odes funèbres</i> de Pier-Luc Lussier et Joël Nadeau-Gauthier : des performances filmées dans des ruines architecturales du Québec, projetées sur plusieurs écrans.",
                 "en": "The <i>Odes funèbres</i> by Pier-Luc Lussier and Joël Nadeau-Gauthier: performances filmed in architectural ruins across Québec, projected on several screens."},
        "shown": [{"fr": "Maison culturelle Armand-Vaillancourt, Saint-André-de-Kamouraska, 28 août au 24 octobre 2026 (AN IN 5)", "en": "Maison culturelle Armand-Vaillancourt, Saint-André-de-Kamouraska, August 28 to October 24, 2026 (AN IN 5)"}],
        "press": [("Culture Bas-Saint-Laurent", "https://www.culturebsl.ca/pleureuses-une-exposition-dart-et-darchitecture-sur-la-documentation-et-la-disparition-du-patrimoine-bati-au-quebec/"),
                  ("Radio-Canada", "https://ici.radio-canada.ca/article/culture/segment/2465510/pleureuse-artistes-architecture-patrimoine")],
    },
    {
        "id": "jamais", "title": "JAMAIS DIRE JAMAIS", "year": "2025", "img": None,
        "format": {"fr": "création théâtrale, compositeur sonore", "en": "theatre creation, sound composer"},
        "text": {"fr": "Quatre ans de co-création (2021-2025), dont cinq résidences avec la dramaturge et les interprètes.",
                 "en": "Four years of co-creation (2021-2025), including five residencies with the playwright and performers."},
        "shown": [{"fr": "Théâtre Aux Écuries, Montréal, 7 au 25 octobre 2025", "en": "Théâtre Aux Écuries, Montréal, October 7-25, 2025"}],
        "link": "https://auxecuries.com/evenements/jamais-dire-jamais/",
    },
    {
        "id": "octocosme", "title": "OCTOCOSM[E]", "year": "2024", "img": "octocosme-1",
        "format": {"fr": "instrument-installation audiovisuel immersif", "en": "immersive audiovisual instrument-installation"},
        "text": {"fr": "Deux instruments interactifs pour explorer les bourdons du quotidien. Chaque paramètre du panneau change à la fois le son et la vidéo projetée.",
                 "en": "Two interactive instruments for exploring everyday drones. Every parameter on the panel changes both the sound and the projected video."},
        "shown": [{"fr": "Première au 25e Mois Multi, Québec, 1er au 11 février 2024", "en": "Premiere at the 25th Mois Multi, Québec City, February 1-11, 2024"},
                  {"fr": "AN IN, Kamouraska, 2024", "en": "AN IN, Kamouraska, 2024"},
                  {"fr": "Prototype au Jam 360 (XN Québec), Mois Multi, février 2023", "en": "Prototype at Jam 360 (XN Québec), Mois Multi, February 2023"}],
        "page": True, "open": True,
    },
    {
        "id": "espoir", "title": "ESPOIR", "year": "2022", "img": "espoir",
        "format": {"fr": "installation audiovisuelle générative", "en": "generative audiovisual installation"},
        "text": {"fr": "Réalisée dans le cadre de l'exposition AN IN II au Centre d'art de Kamouraska.",
                 "en": "Made for the AN IN II exhibition at the Centre d'art de Kamouraska."},
    },
    {
        "id": "tumultes", "title": "TUMULTES", "year": "2019", "img": "tumultes",
        "format": {"fr": "performance audiovisuelle, 30 min", "en": "audiovisual performance, 30 min"},
        "text": {"fr": "En duo avec <a href=\"https://www.xavierm.ca/\">Xavier Ménard</a>. Composition audiovisuelle, lutherie audionumérique, traitements audiovisuels en direct. Résidence avec le Laboratoire de musique contemporaine de Montréal et Codes d'accès.",
                 "en": "A duo with <a href=\"https://www.xavierm.ca/\">Xavier Ménard</a>. Audiovisual composition, digital instrument building, live audiovisual processing. Residency with the Laboratoire de musique contemporaine de Montréal and Codes d'accès."},
        "shown": [{"fr": "Suoni Per Il Popolo, Montréal, 12 juin 2019", "en": "Suoni Per Il Popolo, Montréal, June 12, 2019"}],
        "gallery": ["tumultes-visuel", "tumultes-1", "tumultes-6"],
        "press": [("Codes d'accès", "https://codesdacces.org/evenement/tumultes/?portfolioCats=29"), ("Francis Lecavalier", "https://francislecavalier.com/portfolio/tumultes/")],
    },
    {
        "id": "ensemble", "title": "ENSEMBLE D'OSCILLATEURS", "year": "2018", "img": "ensemble-osc",
        "format": {"fr": "album, 4 compositions, 46:51", "en": "album, 4 compositions, 46:51"},
        "text": {"fr": "Paru sous l'étiquette américaine LINE. Performance et arrangements.",
                 "en": "Released on the American label LINE. Performance and arrangements."},
        "gallery": ["ensemble", "ensemble-live"],
        "press": [("LINE_098", "http://www.lineimprint.com/editions/sound/line_098/")],
    },
    {
        "id": "corollaire", "title": "COROLLAIRE", "year": "2018", "img": "corollaire",
        "format": {"fr": "vidéomusique, 4:51", "en": "videomusic, 4:51"},
        "text": {"fr": "Vidéomusique expérimentale.", "en": "Experimental videomusic."},
        "shown": [{"fr": "Seeing Sound Symposium, Bath Spa University, R.-U., mars 2018", "en": "Seeing Sound Symposium, Bath Spa University, UK, March 2018"},
                  {"fr": "EviMus Festival, Sarrebruck, Allemagne, novembre 2018", "en": "EviMus Festival, Saarbrücken, Germany, November 2018"},
                  {"fr": "Grande rencontre des arts médiatiques, Les Percéides, Percé, août 2018", "en": "Grande rencontre des arts médiatiques, Les Percéides, Percé, August 2018"},
                  {"fr": "Ultrasons et SOIR, Montréal, 2018", "en": "Ultrasons and SOIR, Montréal, 2018"}],
        "gallery": ["corollaire-2"],
        "press": [("Quartier Libre", "http://quartierlibre.ca/laudiovisuel-montrelais-celebre-outre-atlantique/")],
    },
    {
        "id": "quebecoiseries", "title": "QUÉBÉCOISERIES", "year": "2018", "img": "quebecoiseries",
        "format": {"fr": "pièce acousmatique stéréo, 9:15", "en": "stereo acousmatic piece, 9:15"},
        "text": {"fr": "4e prix, Jeu de temps / Times Play (JTTP) 2018.", "en": "4th prize, Jeu de temps / Times Play (JTTP) 2018."},
        "shown": [{"fr": "Ultrasons, Salle Claude-Champagne, Montréal, avril 2018", "en": "Ultrasons, Salle Claude-Champagne, Montréal, April 2018"},
                  {"fr": "Sound Junction Festival, University of Sheffield, R.-U., avril 2019", "en": "Sound Junction Festival, University of Sheffield, UK, April 2019"},
                  {"fr": "Sélection, Diffrazioni, Firenze Multimedia Festival", "en": "Selection, Diffrazioni, Firenze Multimedia Festival"}],
        "press": [("JTTP 2018", "https://jttp.sonus.ca/2018/index_fr.html"), ("SoundCloud", "https://soundcloud.com/vincentfillion/quebecoiseries")],
    },
    {
        "id": "tvdf", "title": "TA VIE DANSE FLOUE", "year": "2018", "img": None,
        "format": {"fr": "création théâtrale, 60 min, conception sonore", "en": "theatre creation, 60 min, sound design"},
        "text": {"fr": "Conception sonore avec Xavier Ménard.", "en": "Sound design with Xavier Ménard."},
        "shown": [{"fr": "Festival Saint-Ambroise Fringe, Théâtre La Chapelle, juin 2018", "en": "Saint-Ambroise Fringe Festival, Théâtre La Chapelle, June 2018"},
                  {"fr": "ZH Festival, Maison de la culture Maisonneuve, juillet 2018", "en": "ZH Festival, Maison de la culture Maisonneuve, July 2018"}],
        "press": [("La Bible urbaine", "https://www.labibleurbaine.com/theatre/ta-vie-danse-floue-dagathe-foucault-dans-le-cadre-de-zh-festival-2018/"), ("Les Méconnus", "https://lesmeconnus.net/zh-festival-2018-ta-vie-danse-floue/")],
    },
    {
        "id": "densifications", "title": "DENSIFICATIONS & STRIDULATIONS", "year": "2017", "img": None,
        "format": {"fr": "pièces acousmatiques octophoniques, 7:11 et 8:52", "en": "octophonic acousmatic pieces, 7:11 and 8:52"},
        "text": {"fr": "Deux pièces pour huit haut-parleurs.", "en": "Two pieces for eight loudspeakers."},
        "shown": [{"fr": "Ultrasons, Salle Claude-Champagne, Montréal, avril 2017", "en": "Ultrasons, Salle Claude-Champagne, Montréal, April 2017"},
                  {"fr": "Burning Man 2018 (projet UNPOP), Black Rock City, Nevada", "en": "Burning Man 2018 (UNPOP project), Black Rock City, Nevada"}],
        "press": [("UNPOP", "http://unpopularmusic.camp/")],
    },
]

# ------------------------------------------------------------ octocosme page
OCTOCOSME = {
    "subtitle": {"fr": "instrument-installation audiovisuel immersif, 2024", "en": "immersive audiovisual instrument-installation, 2024"},
    "meta": [
        ({"fr": "année", "en": "year"}, "2024"),
        ({"fr": "première", "en": "premiere"}, {"fr": "25e Mois Multi, Québec, 1er au 11 février 2024", "en": "25th Mois Multi, Québec City, February 1-11, 2024"}),
        ({"fr": "aussi présenté", "en": "also shown"}, {"fr": "AN IN, Kamouraska, 2024", "en": "AN IN, Kamouraska, 2024"}),
        ({"fr": "prototype", "en": "prototype"}, {"fr": "Jam 360 (XN Québec), Mois Multi, 25 février 2023", "en": "Jam 360 (XN Québec), Mois Multi, February 25, 2023"}),
        ({"fr": "format", "en": "format"}, {"fr": "2 instruments, projection, son", "en": "2 instruments, projection, sound"}),
        ({"fr": "soutien", "en": "support"}, {"fr": "Première Ovation, XN Québec, Conseil des arts du Canada", "en": "Première Ovation, XN Québec, Canada Council for the Arts"}),
    ],
    "body": {
        "fr": [
            "OCTOCOSM[E] est une installation immersive qui invite le public à manipuler deux instruments interactifs afin d'explorer les possibilités sonores et visuelles des bourdons du quotidien.",
            "Les bourdons sont des sons continus évoluant partout autour de nous. Vent, rivières, chantiers de construction, autoroutes, néons, réfrigérateurs, sécheuses… ils font partie de notre vie de tous les jours, pour le meilleur et pour le pire !",
            "Le mode de fonctionnement des instruments associe la synthèse sonore d'inspiration analogique à la vidéo expérimentale en 3D. Ils sont composés de générateurs de matière qui produisent des sons, des formes et des textures simples, colorées et complémentaires. Au toucher, chaque paramètre de leur panneau de contrôle modifie à la fois le son et la vidéo projetés. Le public peut interagir avec les instruments librement et sans connaissance préalable, permettant la découverte de la synthèse audiovisuelle par l'expérimentation et la création en temps réel.",
            "L'installation offre aux participant·e·s la chance de se plonger dans l'état exploratoire dans lequel se met l'artiste lors du processus de création. Par sa multiplicité, elle rend aussi possible une expérience collaborative et partagée au sein du public. Venez vous retrouver au cœur et aux commandes de l'œuvre en la faisant réagir selon votre inspiration du moment !",
            "OCTOCOSM[E] a bénéficié du soutien financier de Première Ovation, d'XN Québec et du Conseil des arts du Canada et a été présentée pour la première fois dans le cadre du 25e Mois Multi à Québec en février 2024.",
        ],
        "en": [
            "OCTOCOSM[E] is an immersive installation that invites the public to play two interactive instruments and explore the sonic and visual possibilities of everyday drones.",
            "Drones are continuous sounds evolving all around us. Wind, rivers, construction sites, highways, neon lights, fridges, dryers… they are part of everyday life, for better or for worse!",
            "The instruments combine analog-inspired sound synthesis with experimental 3D video. They are built from matter generators that produce simple, colourful, complementary sounds, shapes and textures. At a touch, every parameter on their control panel changes both the sound and the projected video. Anyone can play them freely with no prior knowledge, discovering audiovisual synthesis through experimentation and real-time creation.",
            "The installation lets participants slip into the exploratory state the artist enters while creating. Through its multiplicity, it also makes a collaborative, shared experience possible within the audience. Come and find yourself at the heart, and at the controls, of the work, making it respond to your inspiration of the moment!",
            "OCTOCOSM[E] received financial support from Première Ovation, XN Québec and the Canada Council for the Arts, and premiered at the 25th Mois Multi in Québec City in February 2024.",
        ],
    },
    "credits": [
        ("Vincent Fillion", {"fr": "direction artistique, conception audiovisuelle et gestion de projet", "en": "artistic direction, audiovisual design and project management"}),
        ("Joël Nadeau-Gauthier", {"fr": "design graphique, conception physique et construction", "en": "graphic design, physical design and construction"}),
        ("Alexandre Burton", {"fr": "conception, programmation et coordination électronique et logicielle", "en": "design, programming, electronic and software coordination"}),
        ("Francis Lecavalier", {"fr": "programmation sonore et data flow", "en": "sound programming and data flow"}),
        ("Louis-Robert Bouchard", {"fr": "conception vidéo", "en": "video design"}),
        ("Lisa Tronca", {"fr": "médiation culturelle, aide à la conception et gestion de projet", "en": "cultural mediation, design assistance and project management"}),
        ("Loup Letac", {"fr": "soudure et optimisation électronique", "en": "soldering and electronic optimization"}),
    ],
    "gallery": ["octocosme-s1", "octocosme-v1", "octocosme-3", "octocosme-p1", "octocosme-v3", "octocosme-s3", "octocosme-v2", "octocosme-p2", "octocosme-s2", "octocosme-2"],
    "press_title": {"fr": "presse", "en": "press"},
    "press": [
        ("XN Québec", "Jam 360 : l'OCTOCOSM[E], un instrument-installation inventé", "https://www.xnquebec.co/lesnouvelles/jam-360-loctocosme-un-instrument-installation-invente/"),
        ("Mois Multi", "OCTOCOSM[E], Mois Multi 2024", "https://moismulti.org/programmation/octocosme/"),
        ("Fisheye Immersive", "En février, le Mois Multi fait de Québec la capitale de l'immersif", "https://fisheyeimmersive.com/article/en-fevrier-le-mois-multi-fait-de-quebec-la-capitale-de-limmersif/"),
        ("Le Soleil", "Cinq expositions à découvrir cette année", "https://www.lesoleil.com/arts/arts-visuels/expositions/2024/01/17/cinq-expositions-a-decouvrir-cette-annee-6ZNQBIJ5X5FDZGWSTJQ7QWNM44/"),
        ("Mon Saint-Roch", "Le retour du Mois Multi", "https://monsaintroch.com/2024/le-retour-du-mois-multi/"),
        ("Mon Saint-Roch", "Mois Multi, 25 ans d'arts multidisciplinaires", "https://monsaintroch.com/2024/mois-multi-un-25-anniversaire-a-celebrer/"),
        ("XN Québec", "Résidence créative à la Charpente des fauves", "https://www.xnquebec.co/en/lesnouvelles/residence-creative-a-la-charpente-des-fauves/"),
        ("Première Ovation", "Arts numériques et arts multi : annonce des boursières et boursiers", "https://www.premiereovation.com/nouvelles/nouvelle.aspx?idactualite=1153"),
    ],
    "support": {"fr": "Ce projet a été réalisé grâce au soutien du Conseil des arts du Canada.",
                "en": "This project was made possible with the support of the Canada Council for the Arts."},
}

# ------------------------------------------------------------------- music
# Source: CV artistique 2026 + dossier de presse 2026. Covers are Bandcamp art ids
# (served from f4.bcbits.com/img/a<art>_16.jpg), album ids feed the embed player.
def R(artist, title, year, album, url, art, role, label=None, award=None):
    return {"artist": artist, "title": title, "year": year, "album": album, "url": url,
            "art": art, "role": role, "label": label, "award": award}

MUSIC = {
    "intro": {
        "fr": "guitare, basse, batterie, voix, synthétiseurs et drum machines, échantillonnage, conception sonore, enregistrement, mixage, matriçage, sonorisation",
        "en": "guitar, bass, drums, vocals, synthesizers and drum machines, sampling, sound design, recording, mixing, mastering, live sound",
    },
    "groups": [
        {
            "title": "Le Winston Band",
            "link": "http://lewinstonband.com/",
            "role": {"fr": "Membre fondateur depuis 2012 : guitare, chant, arrangements, production, réalisation, direction technique et de tournée. Plus de 600 spectacles au Canada, en Europe et aux États-Unis.",
                     "en": "Founding member since 2012: guitar, vocals, arrangements, production, technical and tour direction. Over 600 shows across Canada, Europe and the United States."},
            "items": [
                R("Le Winston Band", "Attention, c'est chaud !", "2026", "256033043", "https://lewinstonband.bandcamp.com/album/attention-cest-chaud", "2832655094",
                  {"fr": "guitare, production, échantillonnage, co-réalisation", "en": "guitar, production, sampling, co-production"}, "Simone Records",
                  {"fr": "ADISQ 2026 · nomination", "en": "ADISQ 2026 · nominated"}),
                R("Le Winston Band", "Winston Express", "2023", "4210120613", "https://lewinstonband.bandcamp.com/album/winston-express", "1264462385",
                  {"fr": "performance, production", "en": "performance, production"}, "Quartier Général",
                  {"fr": "GAMIQ 2023 · nomination", "en": "GAMIQ 2023 · nominated"}),
                R("Le Winston Band", "Enwèye à Lafayette", "2021", "1939655176", "https://lewinstonband.bandcamp.com/album/enw-ye-lafayette", "2376875818",
                  {"fr": "performance, enregistrement, production", "en": "performance, recording, production"}, "Quartier Général",
                  {"fr": "GAMIQ 2022 · lauréat", "en": "GAMIQ 2022 · winner"}),
                R("Le Winston Band", "Live au Mardi Gras 2020", "2020", "3852206652", "https://lewinstonband.bandcamp.com/album/live-au-mardi-gras-2020", "0276608230",
                  {"fr": "performance, enregistrement, production", "en": "performance, recording, production"}, "Quartier Général",
                  {"fr": "GAMIQ 2020 · nomination", "en": "GAMIQ 2020 · nominated"}),
                R("Le Winston Band", "Zig Zag Zydeco Zoo", "2019", "2609034221", "https://lewinstonband.bandcamp.com/album/zig-zag-zydeco-zoo", "0624136134",
                  {"fr": "performance, production", "en": "performance, production"}, "Quartier Général",
                  {"fr": "ADISQ 2019 · nomination", "en": "ADISQ 2019 · nominated"}),
                R("Le Winston Band", "Bolton Boogie", "2016", "667792304", "https://lewinstonband.bandcamp.com/album/bolton-boogie", "1560834614",
                  {"fr": "performance, production", "en": "performance, production"}),
                R("Le Winston Band", "Rembobine", "2015", "2109507987", "https://lewinstonband.bandcamp.com/album/rembobine", "4021169293",
                  {"fr": "production, performance", "en": "production, performance"}),
                R("Le Winston Band", "Canajun", "2014", "3005487984", "https://lewinstonband.bandcamp.com/album/canajun", "1136247744",
                  {"fr": "performance", "en": "performance"}),
            ],
        },
        {
            "title": {"fr": "Groupes et projets", "en": "Bands and projects"},
            "role": {"fr": "pas de signal (depuis 2021), possibles (depuis 2020), Punir les corps (2017-2022), VAPEUR (2010-2018).",
                     "en": "pas de signal (since 2021), possibles (since 2020), Punir les corps (2017-2022), VAPEUR (2010-2018)."},
            "items": [
                R("pas de signal", "13h07", "2025", "633380538", "https://pasdesignal.bandcamp.com/album/13h07", "3085318047",
                  {"fr": "réalisation, mixage", "en": "production, mixing"}),
                R("possibles", "possibles", "2024", "2171787328", "https://possibles.bandcamp.com/album/possibles", "2425492465",
                  {"fr": "production, composition, performance, enregistrement, mixage", "en": "production, composition, performance, recording, mixing"}),
                R("pas de signal", "pas de signal", "2023", "1614061546", "https://pasdesignal.bandcamp.com/album/pas-de-signal", "2102108697",
                  {"fr": "performance, production, réalisation, enregistrement, mixage, matriçage", "en": "performance, production, recording, mixing, mastering"}),
                R("Punir les corps", "In Vibro", "2021", "2231731941", "https://punirlescorps.bandcamp.com/album/in-vibro", "2603061384",
                  {"fr": "performance, production, mixage", "en": "performance, production, mixing"}),
                R("VAPEUR", "l'indifférence", "2017", "175599497", "https://vapeur.bandcamp.com/album/lindiff-rence-2", "2571038608",
                  {"fr": "performance, enregistrement, production, mixage", "en": "performance, recording, production, mixing"}),
                R("VAPEUR", "l'effort", "2016", "4166070360", "https://vapeur.bandcamp.com/album/leffort", "0579795824",
                  {"fr": "matriçage, performance", "en": "mastering, performance"}),
            ],
        },
        {
            "title": {"fr": "Au studio, pour d'autres", "en": "In the studio, for others"},
            "role": {"fr": "Mixage et matriçage.", "en": "Mixing and mastering."},
            "items": [
                R("Couleur Dauphin", "Cadeau Rochiste", "2024", "471544934", "https://couleurdauphin.bandcamp.com/album/cadeau-rochiste", "1510769245",
                  {"fr": "co-mixage, matriçage", "en": "co-mixing, mastering"}),
                R("Folaube", "Lâcher les fauves", "2023", "2737837938", "https://folaube.bandcamp.com/album/l-cher-les-fauves-3", "1219842226",
                  {"fr": "mixage, matriçage", "en": "mixing, mastering"}),
                R("Tribunal", "Carte XD", "2021", "1734555548", "https://tribunal.bandcamp.com/album/carte-xd", "3163258873",
                  {"fr": "réalisation, enregistrement, mixage, matriçage", "en": "production, recording, mixing, mastering"}),
            ],
        },
    ],
}

# ------------------------------------------------------------------ studio
STUDIO = {
    "intro": {
        "fr": "Un studio, pas une usine. Je travaille surtout avec des artistes indépendant·e·s et des projets autoproduits.",
        "en": "A studio, not a factory. I mostly work with independent artists and self-released projects.",
    },
    "services": [
        ("mix", {"fr": "Mixage", "en": "Mixing"},
         {"fr": "pas de signal, possibles, Punir les corps, Folaube, Tribunal. Un mix qui sert la chanson et garde ses aspérités.",
          "en": "pas de signal, possibles, Punir les corps, Folaube, Tribunal. A mix that serves the song and keeps its rough edges."}),
        ("master", {"fr": "Matriçage", "en": "Mastering"},
         {"fr": "pas de signal, Couleur Dauphin, Folaube, Tribunal, VAPEUR. Fort quand il le faut, sans écraser la dynamique.",
          "en": "pas de signal, Couleur Dauphin, Folaube, Tribunal, VAPEUR. Loud when it should be, without crushing the dynamics."}),
        ("prod", {"fr": "Réalisation", "en": "Production"},
         {"fr": "Réalisation d'albums, arrangements et enregistrement : Le Winston Band, pas de signal, possibles.",
          "en": "Album production, arrangements and recording: Le Winston Band, pas de signal, possibles."}),
        ("sound", {"fr": "Conception sonore", "en": "Sound design"},
         {"fr": "Pour le théâtre (Jamais dire jamais, Ta vie danse floue), l'installation, la vidéo et le multicanal.",
          "en": "For theatre (Jamais dire jamais, Ta vie danse floue), installation, video and multichannel."}),
        ("vj", {"fr": "VJ et visuels live", "en": "VJ and live visuals"},
         {"fr": "Visuels joués en direct avec mon propre instrument, Palinopsia, synchronisés à la musique par OSC et Ableton Link. Projection en dôme possible.",
          "en": "Visuals played live on my own instrument, Palinopsia, synced to the music over OSC and Ableton Link. Dome projection possible."}),
        ("dev", {"fr": "Développement créatif", "en": "Creative development"},
         {"fr": "Instruments, installations interactives et outils sur mesure : C/C++, DSP, WebGL, Electron, Max, Pure Data.",
          "en": "Instruments, interactive installations and custom tools: C/C++, DSP, WebGL, Electron, Max, Pure Data."}),
    ],
    "rates": {
        "fr": "Tarifs sur demande, adaptés aux projets indépendants. Écrivez-moi avec une description du projet et un lien vers vos maquettes.",
        "en": "Rates on request, adapted to independent projects. Write me with a description of the project and a link to your demos.",
    },
    "cta": {"fr": "Démarrer un projet →", "en": "Start a project →"},
    "credits_title": {"fr": "quelques mixages et matriçages", "en": "selected mixing and mastering"},
    "credits_more": {"fr": "toute la discographie", "en": "full discography"},
}

# --------------------------------------------------------------------- lab
LAB = {
    "intro": {
        "fr": "Depuis 2026, je conçois des instruments et effets audionumériques sous le nom de Filliformes, et je les partage : tout est libre (open-source) et sur GitHub. Appuyez sur les pads pour entendre le caractère de chaque module pour l'Ableton Move (des esquisses jouées dans votre navigateur, pas les vrais moteurs).",
        "en": "Since 2026 I have been designing digital audio instruments and effects under the name Filliformes, and sharing them: everything is open source and on GitHub. Press the pads to hear each Ableton Move module's character (sketches played in your browser, not the real engines).",
    },
    "instruments_title": {"fr": "instruments", "en": "instruments"},
    "pads_title": {"fr": "modules pour l'Ableton Move (Schwung)", "en": "Ableton Move modules (Schwung)"},
    "screen_idle": {"fr": "APPUYEZ SUR UN PAD", "en": "PRESS A PAD"},
    "empty": {"fr": "emplacement libre", "en": "free slot"},
    "list_title": {"fr": "tout, en liste", "en": "everything, as a list"},
    "cats": {
        "synth": {"fr": "synthé", "en": "synth"},
        "drum": {"fr": "batterie", "en": "drums"},
        "fx": {"fr": "effet", "en": "effect"},
        "midi": {"fr": "midi", "en": "midi"},
        "loop": {"fr": "boucleur", "en": "looper"},
        "all": {"fr": "tout", "en": "all"},
    },
}

INSTRUMENTS = [
    {
        "name": "Palinopsia", "tag": "v1.3.4", "repo": "palinopsia",
        "stack": "Electron · React · WebGL2 · ISF · OSC",
        "text": {"fr": "Instrument visuel joué en OSC : compositeur à quatre couches de shaders ISF, des dizaines de générateurs et d'effets, sortie NDI/Spout/Syphon, prêt pour le dôme. Le pendant visuel de pandore et de dataFLOU.",
                 "en": "An OSC-played visual instrument: a four-layer ISF shader compositor with dozens of generators and effects, NDI/Spout/Syphon out, dome-ready. The visual counterpart of pandore and dataFLOU."},
    },
    {
        "name": "pandore", "tag": "hardware", "repo": "pandore",
        "stack": "LattePanda Mu · C · Linux",
        "text": {"fr": "Plateforme libre de prototypage d'instruments audionumériques autour du LattePanda Mu, conçue en résidence chez Artificiel.",
                 "en": "An open-source platform for prototyping digital audio instruments around the LattePanda Mu, designed in residency at Artificiel."},
    },
    {
        "name": "dataFLOU", "tag": "compositor", "repo": "datacomposa",
        "stack": "Electron · TypeScript · OSC · MIDI",
        "text": {"fr": "Compositeur de scènes OSC : séquenceur OSC/MIDI multi-destinations avec modulateurs, MIDI Learn, grille de scènes et ligne du temps.",
                 "en": "An OSC scene compositor: a multi-destination OSC/MIDI sequencer with modulators, MIDI Learn, a scene grid and a timeline."},
    },
    {
        "name": "RECORDA", "tag": "iOS", "repo": "recorda-manual",
        "stack": "iPhone",
        "text": {"fr": "Une enregistreuse à cassette de poche pour iPhone, qui se joue comme un instrument.",
                 "en": "A handheld tape recorder for iPhone, played like an instrument."},
    },
    {
        "name": "Video-Generators", "tag": "GLSL", "repo": "Video-Generators",
        "stack": "ISF · GLSL",
        "text": {"fr": "Générateurs vidéo en format de shader ISF, utilisables dans n'importe quel hôte ISF.",
                 "en": "Video generators in ISF shader format, usable in any ISF host."},
    },
]

# Ableton Move / Schwung modules. cat: synth | drum | fx | midi | loop
MODULES = [
    ("aphex", "synth", "C", {"fr": "Synthé monophonique hybride Korg MS-10/MS-20 : filtres KORG-35/OTA et baie de raccordement.", "en": "Korg MS-10/MS-20 hybrid mono synth: KORG-35/OTA filters and a patchbay."}),
    ("denis", "synth", "C", {"fr": "Synthé West Coast monophonique inspiré du Serge : matrice de modulation bipolaire, oscillateurs complexes.", "en": "Monophonic West Coast synth inspired by Serge: bipolar modulation matrix, complex oscillators."}),
    ("essaim", "synth", "C", {"fr": "Essaim de 32 oscillateurs rythmiques qui se déclenchent eux-mêmes : FM, filtres SVF, gammes.", "en": "A swarm of 32 self-triggering rhythmic oscillators: FM, SVF filters, scale quantization."}),
    ("dissolver", "synth", "C", {"fr": "Générateur de nappes spectrales : dissout les transitoires en textures ambiantes.", "en": "Spectral pad generator: dissolves transients into evolving ambient textures."}),
    ("fizzik", "synth", "C", {"fr": "Synthétiseur à modélisation physique.", "en": "Physical modelling synthesizer."}),
    ("mello", "synth", "C", {"fr": "Émulation de Mellotron : section ruban, plusieurs préamplis, multi-effets intégré.", "en": "Mellotron emulation: tape section, several preamp models, built-in multi-FX."}),
    ("wurl", "synth", "C", {"fr": "Piano électrique Wurlitzer 200A en modélisation physique (port d'OpenWurli).", "en": "Physically modelled Wurlitzer 200A electric piano (OpenWurli port)."}),
    ("concat", "synth", "C", {"fr": "Instrument de synthèse concaténative par corpus.", "en": "Corpus-based concatenative synthesis instrument."}),
    ("forge", "drum", "C", {"fr": "Batterie hybride FM/soustractive 8 voix : morphing de kits, filtre ladder auto-oscillant, 137 kits.", "en": "8-voice FM/subtractive drum synth: kit morphing, self-oscillating ladder filter, 137 kits."}),
    ("krautdrums", "drum", "C", {"fr": "Boîte à rythmes tonale 16 voix d'après l'Elka Drummer One (1969), échos à bande et plaques.", "en": "16-voice tonal drum machine after the 1969 Elka Drummer One, with tape echoes and plates."}),
    ("weird-dreams", "drum", "C", {"fr": "Boîte à rythmes analogique 8 voix : 64 kits et effets de bus.", "en": "8-voice analog drum machine: 64 kits and bus effects."}),
    ("signal", "drum", "C", {"fr": "Générateur rythmique polymétrique de microsons, moteur breakbeat, morphing A/B.", "en": "Polymetric microsound rhythm generator with a breakbeat engine and A/B morph."}),
    ("verglas", "fx", "C++", {"fr": "Processeur granulaire Clouds (Mutable Instruments) : granulaire, étirement, boucleur, spectral.", "en": "Mutable Instruments Clouds granular processor: granular, stretch, looper, spectral."}),
    ("gresil", "fx", "C++", {"fr": "Textures granulaires Beads (Mutable Instruments).", "en": "Mutable Instruments Beads granular textures."}),
    ("boris", "fx", "C", {"fr": "Granulaire temps réel avec capture de l'entrée et synchro MIDI.", "en": "Real-time granular effect with live input capture and MIDI sync."}),
    ("deforme", "fx", "C++", {"fr": "Méta-modulateur Warps + Parasites avec routage de modulation entre les pistes.", "en": "Warps + Parasites meta-modulator with cross-track modulation routing."}),
    ("palette", "fx", "C", {"fr": "Multi-effet sériel à 4 emplacements, 24 effets réordonnables.", "en": "4-slot serial multi-effect, 24 reorderable effects."}),
    ("super-boom", "fx", "C", {"fr": "Destructeur de bus maître d'après l'OTO Boum : préamplis, saturation, banc de filtres, vocodeur, ruban.", "en": "OTO Boum-inspired master bus destructor: preamps, saturation, filterbank, vocoder, tape."}),
    ("spectra", "fx", "C", {"fr": "Résonateur spectral multibande qui suit la hauteur : 12 gammes × 12 toniques.", "en": "Pitch-tracking multiband spectral resonator: 12 scales × 12 roots."}),
    ("structor", "fx", "C", {"fr": "Déconstructeur de musique concrète : 8 modes algorithmiques, filtrage par grain.", "en": "Musique concrète deconstructor: 8 algorithmic modes, per-grain filtering."}),
    ("punchfx", "fx", "C", {"fr": "16 effets « punch-in » sensibles à la pression, à la PO-33.", "en": "16 pressure-sensitive punch-in effects, PO-33 style."}),
    ("euclidrum", "midi", "C", {"fr": "Séquenceur euclidien génératif 8 pistes : mutation, dérive, sorties CC.", "en": "8-lane generative Euclidean sequencer: mutation, drift, CC outs."}),
    ("genera", "midi", "C", {"fr": "Séquenceur génératif de notes et d'accords : 7 modes, stutter, 20 gammes.", "en": "Generative note and chord sequencer: 7 modes, stutter, 20 scales."}),
    ("loopex", "loop", "C", {"fr": "Boucleur à bande live, 16 pistes.", "en": "16-track live tape looper."}),
    ("magneto", "loop", "C", {"fr": "Boucleur et enregistreur cassette stéréo, avec effets de bande.", "en": "Stereo cassette looper and recorder, with tape effects."}),
]

# -------------------------------------------------------------------- about
ABOUT = {
    "facts": [
        ({"fr": "né", "en": "born"}, {"fr": "Montréal, 1994", "en": "Montréal, 1994"}),
        ({"fr": "vit", "en": "lives"}, {"fr": "Montréal", "en": "Montréal"}),
        ({"fr": "formation", "en": "studies"}, {"fr": "Maîtrise en composition et création sonore, UdeM, dir. Myriam Boucher (2025-2027) · B. musiques numériques, UdeM (2018)", "en": "Master's in composition and sound creation, UdeM, supervised by Myriam Boucher (2025-2027) · B. digital music, UdeM (2018)"}),
        ({"fr": "groupes", "en": "bands"}, {"fr": "Le Winston Band, possibles, pas de signal", "en": "Le Winston Band, possibles, pas de signal"}),
        ({"fr": "cofondateur", "en": "co-founder"}, {"fr": "l'AN IN et le Studio Michel, Kamouraska (2021)", "en": "AN IN and Studio Michel, Kamouraska (2021)"}),
        ({"fr": "distinctions", "en": "awards"}, {"fr": "GAMIQ 2022, lauréat (Le Winston Band) · ADISQ 2019 et 2026, nominations · JTTP 2018, 4e prix", "en": "GAMIQ 2022, winner (Le Winston Band) · ADISQ 2019 and 2026, nominations · JTTP 2018, 4th prize"}),
    ],
    # Source: "Biographie FR 2026" (Vincent), verbatim.
    "body": {
        "fr": [
            "La démarche multidisciplinaire de Vincent Fillion prend racine dans la musique pop et rock. Un bac en musiques numériques à l'Université de Montréal le plonge ensuite dans l'art sonore, l'expérimental et l'audiovisuel. Il y développe une avidité pour la démocratisation des pratiques liées aux arts technologiques.",
            "La notion de simplexité audiovisuelle est intimement liée à son corpus d'œuvres, qui comprend pièces acousmatiques, vidéomusique, performance audiovisuelle et installations. En découle un besoin d'inventer de nouveaux moyens d'expression expérimentaux dénués de la pression de performance qu'implique la pratique d'un instrument de musique traditionnel. À travers ce parcours, il développe une expertise en logiciels libres, électronique et programmation créative.",
            "Son premier projet d'instrument-installation, OCTOCOSM[E], est présenté au Mois Multi et à l'AN IN 2024. Depuis 2026, il développe des instruments et effets audionumériques sous la bannière Filliformes. Ce travail se déploie sur Pandore, une plateforme ouverte de prototypage d'instruments audionumériques en cours de développement.",
            "Il possède également une importante expérience scénique au sein d'ensembles variés, allant du rock à l'électro en passant par l'expérimental. Comme membre fondateur du groupe Le Winston Band depuis 2012, il a participé à des dizaines de tournées nationales et internationales, ainsi qu'à la réalisation de plusieurs albums, mini-albums et vidéoclips.",
            "Son travail a été présenté dans plusieurs festivals internationaux (Allemagne, États-Unis, Royaume-Uni, Canada). Il poursuit actuellement cette démarche en lutherie numérique, installation, performance, composition musicale et création audiovisuelle.",
        ],
        "en": [
            "Vincent Fillion's multidisciplinary practice is rooted in pop and rock. A bachelor's in digital music at the Université de Montréal then drew him into sound art, experimental music and audiovisual work, and gave him a hunger for democratizing technological art practices.",
            "The notion of audiovisual simplexity runs through his body of work, which spans acousmatic pieces, videomusic, audiovisual performance and installations. From it comes a need to invent new experimental means of expression, free from the performance pressure that comes with playing a traditional instrument. Along the way, he developed expertise in free software, electronics and creative coding.",
            "His first instrument-installation, OCTOCOSM[E], was presented at Mois Multi and AN IN in 2024. Since 2026, he has been developing digital audio instruments and effects under the Filliformes banner. This work runs on Pandore, an open platform for prototyping digital audio instruments, currently in development.",
            "He also has extensive stage experience in a wide range of ensembles, from rock to electronic to experimental. As a founding member of Le Winston Band since 2012, he has taken part in dozens of national and international tours and in the making of several albums, EPs and music videos.",
            "His work has been presented at international festivals (Germany, United States, United Kingdom, Canada). He continues this path through digital instrument building, installation, performance, music composition and audiovisual creation.",
        ],
    },
}

# ------------------------------------------------------------------ contact
CONTACT = {
    "intro": {
        "fr": "Mixage, matriçage, réalisation, VJ, instrument sur mesure ou simple question : écrivez-moi.",
        "en": "Mixing, mastering, production, VJ, a custom instrument or just a question: write me.",
    },
    "copy": {"fr": "copier", "en": "copy"},
    "copied": {"fr": "copié ✓", "en": "copied ✓"},
    "composer_title": {"fr": "ou composez votre message ici", "en": "or compose your message here"},
    "composer_note": {
        "fr": "Ce formulaire n'envoie rien à personne : il ouvre votre propre logiciel de courriel avec le message prêt.",
        "en": "This form sends nothing anywhere: it opens your own email app with the message ready.",
    },
    "f_name": {"fr": "nom", "en": "name"},
    "f_type": {"fr": "type de demande", "en": "request type"},
    "f_msg": {"fr": "message", "en": "message"},
    "f_send": {"fr": "ouvrir dans mon courriel →", "en": "open in my email →"},
    "types": {
        # same order as STUDIO["services"] so studio cards can preselect the type
        "fr": ["mixage", "matriçage", "réalisation", "conception sonore", "vj / visuels", "développement", "diffusion / programmation", "autre"],
        "en": ["mixing", "mastering", "production", "sound design", "vj / visuals", "development", "presenting / booking", "other"],
    },
    "elsewhere": {"fr": "ailleurs", "en": "elsewhere"},
}
