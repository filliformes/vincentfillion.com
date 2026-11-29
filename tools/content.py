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
    ("dates",     "dates",      "dates",       "dates",        "dates",      True),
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
    "listen": {"fr": "écouter", "en": "listen"},
    "back_projects": {"fr": "projets", "en": "projects"},
    "on_github": {"fr": "ouvrir sur GitHub", "en": "open on GitHub"},
    "selected": {"fr": "projets choisis", "en": "selected work"},
    "all_projects": {"fr": "tous les projets", "en": "all projects"},
    "others": {"fr": "autres projets", "en": "other projects"},
    "for_others": {"fr": "pour les autres", "en": "for others"},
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
        "fr": "Vincent Fillion est un artiste pluridisciplinaire basé à Montréal. Membre des groupes <a href=\"http://lewinstonband.com/\">Le Winston Band</a>, <a href=\"https://possibles.bandcamp.com/\">possibles</a> et <a href=\"https://pasdesignal.bandcamp.com/\">pas de signal</a>, il conçoit aussi des instruments et effets audiovisuels sous le nom de <a href=\"https://github.com/filliformes\">Filliformes</a>.",
        "en": "Vincent Fillion is a multidisciplinary artist based in Montréal. A member of <a href=\"http://lewinstonband.com/\">Le Winston Band</a>, <a href=\"https://possibles.bandcamp.com/\">possibles</a> and <a href=\"https://pasdesignal.bandcamp.com/\">pas de signal</a>, he also designs audiovisual instruments and effects under the name <a href=\"https://github.com/filliformes\">Filliformes</a>.",
    },
    "featured": ["octocosme", "tumultes", "kamouropsie", "corollaire"],
    "now_title": {"fr": "dates", "en": "dates"},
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
# Projects made for others (theatre, museum, shows): listed under "pour les autres" on the projects page, in this order.
FOR_OTHERS = ["troie", "onirarium", "pleureuses", "jamais", "tvdf"]

PROJECTS = [
    {
        "id": "impressions", "title": "IMPRESSION[S]", "year": {"fr": "en cours", "en": "ongoing"}, "img": None,
        "format": {"fr": "recherche-création, maîtrise (UdeM)", "en": "research-creation, master's (UdeM)"},
        "text": {"fr": "Installation performative : trois instruments (RES, PHASMA, ESSAIM) s'écoutent sur un réseau fermé, autour d'un cercle de rétroprojection. Le public n'en perçoit que des impressions. Lumière et projection : Palinopsia.",
                 "en": "A performative installation: three instruments (RES, PHASMA, ESSAIM) listen to each other on a closed network, around a rear-projection circle. The audience only gets impressions of it. Light and projection: Palinopsia."},
        "note": {"fr": "Œuvre finale de ma maîtrise en composition et création sonore (dir. Myriam Boucher), performance publique en juin 2027.",
                 "en": "Final work of my master's in composition and sound creation (supervised by Myriam Boucher), public performance in June 2027."},
        "link": "https://github.com/filliformes/impressions",
    },
    {
        "id": "troie", "title": "LA GRÈCE DES HÉROS. AU TEMPS DE TROIE", "year": "2026-2027", "img": None,
        "format": {"fr": "exposition, Pointe-à-Callière · conception sonore pour Méduse Audio", "en": "exhibition, Pointe-à-Callière · sound design for Méduse Audio"},
        "text": {"fr": "Conception sonore réalisée comme collaborateur de Méduse Audio (Marc-Olivier Germain).",
                 "en": "Sound design as a collaborator of Méduse Audio (Marc-Olivier Germain)."},
        "note": {"fr": "Pour l'exposition de Pointe-à-Callière, cité d'archéologie et d'histoire de Montréal.",
                 "en": "For the exhibition at Pointe-à-Callière, Montréal's archaeology and history complex."},
        "shown": [{"fr": "Pointe-à-Callière, Montréal, 4 juin 2026 au 7 mars 2027", "en": "Pointe-à-Callière, Montréal, June 4, 2026 to March 7, 2027"}],
        "press": [("Pointe-à-Callière", "https://pacmusee.qc.ca/fr/expositions/detail/grece-des-heros-temps-de-troie/"), ("Méduse Audio", "https://meduseaudio.com/")],
    },
    {
        "id": "onirarium", "title": "ONIRARIUM", "year": "2026", "img": None,
        "format": {"fr": "installation immersive pour enfants, Pestacle Studio · conception et implémentation interactive, développement logiciel, électronique",
                   "en": "immersive installation for children, Pestacle Studio · interactive design and implementation, software development, electronics"},
        "text": {"fr": "Une installation immersive et ludique où l'imaginaire, le mouvement, la lecture et la créativité se rencontrent : une zone pastel entre rêve éveillé, décor fantasmagorique et terrain de jeu.",
                 "en": "An immersive, playful installation where imagination, movement, reading and creativity meet: a pastel zone between daydream, phantasmagoric set and playground."},
        "note": {"fr": "Pour Pestacle Studio, pour les enfants de 0 à 12 ans.",
                 "en": "For Pestacle Studio, for children aged 0 to 12."},
        "press": [("Pestacle Studio", "https://www.pestaclemtl.com/about-3"), ("Instagram", "https://www.instagram.com/p/DYveqmOkfy9/")],
    },
    {
        "id": "kamouropsie", "title": "KAMOUROPSIE", "year": "2026", "img": "kamouropsie",
        "credit": {"fr": "photo : Léane Tremblay", "en": "photo: Léane Tremblay"},
        "format": {"fr": "installation audiovisuelle : mur sonore et projection circulaire", "en": "audiovisual installation: a sound wall and a circular projection"},
        "text": {"fr": "Un mur sonore et une projection circulaire.",
                 "en": "A sound wall and a circular projection."},
        "note": {"fr": "Présentée à l'AN IN 5, au Centre d'art de Kamouraska.",
                 "en": "Shown at AN IN 5, Centre d'art de Kamouraska."},
        "shown": [{"fr": "AN IN 5, Kamouraska, 16 au 25 octobre 2026", "en": "AN IN 5, Kamouraska, October 16-25, 2026"}],
        "press": [("collectif AN IN", "https://www.collectifanin.com/an-in-iii-1-1")],
        "link": "https://github.com/filliformes/kamouropsie",
    },
    {
        "id": "cosmes", "title": "COSME[S]", "year": "2026", "img": "cosmes", "focus": "50% 22%",
        "format": {"fr": "performance audiovisuelle", "en": "audiovisual performance"},
        "text": {"fr": "Une performance audiovisuelle autour d'OCTOCOSM[E] et de datacomposa, un logiciel de composition OSC.",
                 "en": "An audiovisual performance around OCTOCOSM[E] and datacomposa, an OSC composition tool."},
        "note": {"fr": "Créée au Studio Artificiel, pendant Juin Génératif.", "en": "Premiered at Studio Artificiel, during Juin Génératif."},
        "shown": [{"fr": "Studio Artificiel (Juin Génératif), Montréal, 13 juin 2026", "en": "Studio Artificiel (Juin Génératif), Montréal, June 13, 2026"}],
        "press": [("Instagram", "https://www.instagram.com/reels/DZx3Kifu6AR/"), ("Artificiel", "https://artificiel.org/juin")],
    },
    {
        "id": "anin", "title": "COLLECTIF AN IN", "year": {"fr": "depuis 2021", "en": "since 2021"}, "img": None,
        "format": {"fr": "exposition automnale au Kamouraska · cofondateur, co-organisation, direction technique", "en": "autumn exhibition in Kamouraska · co-founder, co-organiser, technical director"},
        "text": {"fr": "Une exposition gratuite d'art contemporain, hors saison touristique, avec des artistes qui réfléchissent au territoire. Dans une région où les lieux de diffusion sont rares, c'est un espace de liberté artistique, tous médiums confondus, et un lieu de rencontre pour la communauté artistique du Bas-Saint-Laurent, émergente comme établie. Le collectif fondateur y expose aussi ses propres propositions : projets critiques sur le patrimoine, installations interactives, musique et projections expérimentales.",
                 "en": "A free contemporary art exhibition, off tourist season, with artists who reflect on the region. Where venues are rare, it is a space of artistic freedom, in every medium, and a meeting place for the Lower St. Lawrence art community, emerging and established alike. The founding collective also shows its own work there: critical projects on heritage, interactive installations, experimental music and projections."},
        "note": {"fr": "COROLLAIRE & QUÉBÉCOISERIES (2021), ESPOIR (2022), CRA$H LE CA$H (2023), OCTOCOSM[E] (2024) et KAMOUROPSIE (2026).",
                 "en": "COROLLAIRE & QUÉBÉCOISERIES (2021), ESPOIR (2022), CRA$H LE CA$H (2023), OCTOCOSM[E] (2024) and KAMOUROPSIE (2026)."},
        "press": [("collectifanin.com", "https://www.collectifanin.com/")],
    },
    {
        "id": "michel", "title": "STUDIO MICHEL", "year": {"fr": "depuis 2021", "en": "since 2021"}, "img": None,
        "format": {"fr": "OBNL, Kamouraska · cofondateur", "en": "non-profit, Kamouraska · co-founder"},
        "text": {"fr": "Studio et résidence, captation et salle de spectacle.", "en": "Studio and residency, recording and performance venue."},
        "press": [("Facebook", "https://www.facebook.com/p/Studio-Michel-61586611172024/"), ("Instagram", "https://www.instagram.com/studio_michel_kamou/")],
    },
    {
        "id": "jfo", "title": "JEU FORMES·ONDES", "year": {"fr": "depuis 2026", "en": "since 2026"}, "img": None,
        "format": {"fr": "jams expérimentaux mensuels · cofondateur, co-organisation, performance", "en": "monthly experimental jams · co-founder, co-organiser, performance"},
        "text": {"fr": "Une série de jams expérimentaux, chaque mois.",
                 "en": "A monthly series of experimental jams."},
        "note": {"fr": "Portée par le Laboratoire formes·ondes de l'UdeM, à La Cale.",
                 "en": "Run by the Laboratoire formes·ondes (UdeM), at La Cale."},
        "press": [("Instagram", "https://www.instagram.com/jeuformesondes"), ("Facebook", "https://www.facebook.com/people/Jeu-formesondes/61594173843991/")],
    },
    {
        "id": "pleureuses", "title": "PLEUREUSES", "year": "2026", "img": None,
        "format": {"fr": "exposition d'art et d'architecture, mixage, matriçage et mapping vidéo", "en": "art and architecture exhibition, mixing, mastering and video mapping"},
        "text": {"fr": "<i>Odes funèbres</i>, de Pier-Luc Lussier et Joël Nadeau-Gauthier.",
                 "en": "<i>Odes funèbres</i>, by Pier-Luc Lussier and Joël Nadeau-Gauthier."},
        "note": {"fr": "Performances filmées dans des ruines architecturales du Québec, projetées sur plusieurs écrans.",
                 "en": "Performances filmed in architectural ruins across Québec, projected on several screens."},
        "shown": [{"fr": "Maison culturelle Armand-Vaillancourt, Saint-André-de-Kamouraska, 28 août au 24 octobre 2026 (AN IN 5)", "en": "Maison culturelle Armand-Vaillancourt, Saint-André-de-Kamouraska, August 28 to October 24, 2026 (AN IN 5)"}],
        "press": [("AN IN 5", "https://www.collectifanin.com/an-in-iii-1-1"), ("Culture Bas-Saint-Laurent", "https://www.culturebsl.ca/pleureuses-une-exposition-dart-et-darchitecture-sur-la-documentation-et-la-disparition-du-patrimoine-bati-au-quebec/"),
                  ("Radio-Canada", "https://ici.radio-canada.ca/article/culture/segment/2465510/pleureuse-artistes-architecture-patrimoine")],
    },
    {
        "id": "jamais", "title": "JAMAIS DIRE JAMAIS", "year": "2025", "img": None,
        "format": {"fr": "création théâtrale, compositeur sonore", "en": "theatre creation, sound composer"},
        "text": {"fr": "Composition sonore d'une création théâtrale.",
                 "en": "Sound composition for a theatre creation."},
        "note": {"fr": "Quatre ans de co-création (2021-2025), dont cinq résidences avec la dramaturge et les interprètes.",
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
        "text": {"fr": "Installation audiovisuelle générative.",
                 "en": "Generative audiovisual installation."},
        # materials: in italics on the left, under format (work pages)
        "materials": {"fr": "text-to-image, synthèse, algorithmes génératifs", "en": "text-to-image, synthesis, generative algorithms"},
        # cartel: the exhibition label, one paragraph per item (work pages)
        "cartel": [
            {"fr": "Une fenêtre de réflexion sur le temps qui passe, l’ennui et le beige du monde. Fascination du monde bactérien sous mes pieds, musique ambiante de moisissure. Nous sommes les microbes de quelqu’un·e d’autre.",
             "en": "A window for reflecting on time passing, boredom and the beige of the world. A fascination with the bacterial world under my feet, ambient music of mould. We are someone else’s microbes."},
            {"fr": "Cette installation est un questionnement sur la recherche de sens en art abstrait à travers la juxtaposition de processus génératifs sonores et visuels.",
             "en": "This installation questions the search for meaning in abstract art by juxtaposing generative sound and visual processes."},
            {"fr": "Les visuels sont générés par le logiciel de text-to-image DALL-E, utilisant l’intelligence artificielle pour interpréter le sens des mots qui y sont inscrits en images. Celles-ci sont ensuite utilisées comme inspiration pour la musique créée en temps réel par des processus aléatoires et diffusés dans l’espace d’exposition.",
             "en": "The visuals are generated by the text-to-image software DALL-E, which uses artificial intelligence to interpret the meaning of the words typed into it as images. These images then inspire the music, created in real time by random processes and played in the exhibition space."},
        ],
        "note": {"fr": "Réalisée dans le cadre de l'exposition AN IN II au Centre d'art de Kamouraska.",
                 "en": "Made for the AN IN II exhibition at the Centre d'art de Kamouraska."},
        "press": [("AN IN II", "https://www.collectifanin.com/an-in-ii")],
    },
    {
        "id": "tumultes", "title": "TUMULTES", "year": "2019", "img": "tumultes",
        "format": {"fr": "performance audiovisuelle, 30 min", "en": "audiovisual performance, 30 min"},
        "text": {"fr": "Composition audiovisuelle, lutherie audionumérique, traitements audiovisuels en direct.",
                 "en": "Audiovisual composition, digital instrument building, live audiovisual processing."},
        "note": {"fr": "En duo avec <a href=\"https://www.xavierm.ca/\">Xavier Ménard</a>. Résidence avec le Laboratoire de musique contemporaine de Montréal et Codes d'accès.",
                 "en": "A duo with <a href=\"https://www.xavierm.ca/\">Xavier Ménard</a>. Residency with the Laboratoire de musique contemporaine de Montréal and Codes d'accès."},
        "materials": {"fr": "planche à ressorts, boîte à musique concrète, DEL audio-réactives, projections vidéo",
                      "en": "spring board, musique concrète box, audio-reactive LEDs, video projection"},
        # summary of the full presentation text
        "cartel": [
            {"fr": "Une performance sur les détresses environnementales et les frustrations de la vie urbaine : gaspillage, lieux contaminés ou abandonnés, pollutions de l’air, sonores et lumineuses causées par les industries et l’étalement urbain.",
             "en": "A performance about environmental distress and the frustrations of urban life: waste, contaminated or abandoned places, and the air, noise and light pollution caused by industry and urban sprawl."},
            {"fr": "Le son naît de la planche à ressorts, un instrument inventé par les artistes, entre violoncelle et métallophone : jouée à mains nues, à l’archet et aux mailloches, amplifiée par micros-contacts et spatialisée en multicanal. S’y ajoute une « boîte à musique concrète », entre décor et instrument. Le tout est traité par ordinateur, synthétiseur, iPad et pédales d’effets.",
             "en": "The sound comes from the spring board, an instrument invented by the artists, somewhere between a cello and a metallophone: played by hand, with bows and mallets, amplified with contact mics and spatialised over many channels. A “musique concrète box”, half set piece, half instrument, joins it. Everything is processed through a computer, a synthesizer, an iPad and effect pedals."},
            {"fr": "À l’image, des bandes DEL audio-réactives posées sur les instruments rythment la scène, et des projections expérimentales (prises de vues urbaines abstraites, vidéo en direct des ressorts, textures analogiques) traduisent les enjeux environnementaux.",
             "en": "On the visual side, audio-reactive LED strips on the instruments set the rhythm on stage, and experimental projections (abstract city footage, live video of the springs, analog textures) translate the environmental themes into images."},
        ],
        "shown": [{"fr": "Suoni Per Il Popolo, Montréal, 12 juin 2019", "en": "Suoni Per Il Popolo, Montréal, June 12, 2019"}],
        "credit": {"fr": "photo : Jonathan Goulet", "en": "photo: Jonathan Goulet"},
        "gallery": ["tumultes-visuel", "tumultes-1", "tumultes-boite", "tumultes-6"],
        "photo_credits": {"tumultes-visuel": "Jonathan Goulet", "tumultes-1": "Jonathan Goulet", "tumultes-boite": "Jonathan Goulet", "tumultes-6": "Jonathan Goulet"},
        "press": [("Codes d'accès", "https://codesdacces.org/evenement/tumultes/?portfolioCats=29"), ("Francis Lecavalier", "https://francislecavalier.com/portfolio/tumultes/")],
    },
    {
        "id": "ensemble", "title": "ENSEMBLE D'OSCILLATEURS", "year": "2018", "img": "ensemble-osc",
        "format": {"fr": "album, 4 compositions, 46:51", "en": "album, 4 compositions, 46:51"},
        "text": {"fr": "Interprète aux oscillateurs, au sein de l'Ensemble d'oscillateurs.",
                 "en": "Oscillator performer in the Ensemble d'oscillateurs."},
        "materials": {"fr": "dix oscillateurs anciens (HP, Olson) en ondes sinusoïdales, générateur de bruit B&K",
                      "en": "ten vintage oscillators (HP, Olson) playing sine waves, B&K noise generator"},
        "note": {"fr": "Paru sous l'étiquette américaine LINE (LINE_098), le 12 octobre 2018.",
                 "en": "Released on the American label LINE (LINE_098), October 12, 2018."},
        # from the album page (lineimprint.bandcamp.com/album/4-compositions)
        "cartel": [
            {"fr": "Un ensemble d'oscillateurs anciens réuni par Nicolas Bernier au secteur des musiques numériques de l'Université de Montréal : une musique d'ondes sinusoïdales, où l'écoute compte plus que le contrôle. L'album réunit trois pièces écrites pour l'ensemble et un arrangement collectif d'une partition graphique.",
             "en": "An ensemble of vintage oscillators gathered by Nicolas Bernier in the digital music department of the Université de Montréal: a music of sine waves, where listening matters more than control. The album brings together three pieces written for the ensemble and a collective arrangement of a graphic score."},
            {"fr": "1. États altérés, Xavier Ménard (2017), 8:58\n2. Shaping Things (A Simple Spectrum), Francisco Meirino (2018), 14:52\n3. Ignis Fatuus (Solis), Kevin Gironnay (2016), 12:45\n4. SYN-Phon, Candas Sisman (2013-2018), 10:16",
             "en": "1. États altérés, Xavier Ménard (2017), 8:58\n2. Shaping Things (A Simple Spectrum), Francisco Meirino (2018), 14:52\n3. Ignis Fatuus (Solis), Kevin Gironnay (2016), 12:45\n4. SYN-Phon, Candas Sisman (2013-2018), 10:16"},
            {"fr": "Direction artistique : Nicolas Bernier. Enregistré et mixé par Nicolas Bernier, matricé par Alexis Langevin-Tétrault. Vincent Fillion joue les oscillateurs des pièces 1 à 3.",
             "en": "Artistic direction: Nicolas Bernier. Recorded and mixed by Nicolas Bernier, mastered by Alexis Langevin-Tétrault. Vincent Fillion plays oscillators on tracks 1 to 3."},
        ],
        # the album, played from Bandcamp
        "bandcamp": "3718587718",
        "gallery": ["ensemble", "ensemble-live"],
        "press": [("Bandcamp (LINE)", "https://lineimprint.bandcamp.com/album/4-compositions"), ("LINE_098", "http://www.lineimprint.com/editions/sound/line_098/")],
    },
    {
        "id": "corollaire", "title": "COROLLAIRE", "year": "2018", "img": "corollaire",
        "format": {"fr": "vidéomusique, 4:52", "en": "videomusic, 4:52"},
        "text": {"fr": "Vidéomusique expérimentale.", "en": "Experimental videomusic."},
        "materials": {"fr": "Super 8 (archives familiales), sources analogiques, traitements numériques",
                      "en": "Super 8 found footage, analog sources, digital processing"},
        "cartel": [
            {"fr": "Exploration d'une mémoire vidéographique familiale inespérée où le bruit des bandes est aussi visuel que sonore.",
             "en": "Corollaire is a videomusic work based on Super 8 found footage. An exploration of unexpected Quebec countryside family video memories where tape noise is as visual as sound, it comes from an impulse to show the past to understand the present, to report what was then beautiful and what was less. In constant oscillation between analog sources and digital processing."},
            {"fr": "Une impulsion de montrer le passé pour comprendre le présent, faire état du beau et du moins.", "en": ""},
            {"fr": "En oscillation constante entre sources analogiques et traitements numériques.", "en": ""},
        ],
        "shown": [{"fr": "Seeing Sound Symposium, Bath Spa University, R.-U., mars 2018", "en": "Seeing Sound Symposium, Bath Spa University, UK, March 2018"},
                  {"fr": "EviMus Festival, Sarrebruck, Allemagne, novembre 2018", "en": "EviMus Festival, Saarbrücken, Germany, November 2018"},
                  {"fr": "Grande rencontre des arts médiatiques, Les Percéides, Percé, août 2018", "en": "Grande rencontre des arts médiatiques, Les Percéides, Percé, August 2018"},
                  {"fr": "Ultrasons et SOIR, Montréal, 2018", "en": "Ultrasons and SOIR, Montréal, 2018"}],
        # the full work, played from Google Drive (file shared "anyone with the link")
        "video": {"drive": "1BlJh4IkT2tHXtj59O9FxyJQ_efreoOEZ"},
        "press": [("Quartier Libre", "http://quartierlibre.ca/laudiovisuel-montrelais-celebre-outre-atlantique/")],
    },
    {
        "id": "quebecoiseries", "title": "QUÉBÉCOISERIES", "year": "2018", "img": "quebecoiseries-wave",
        "format": {"fr": "pièce acousmatique stéréo, 9:15", "en": "stereo acousmatic piece, 9:15"},
        "text": {"fr": "Musique acousmatique.", "en": "Acousmatic music."},
        "materials": {"fr": "échantillonnage, traitement ; fichier stéréo 24 bits / 48 kHz",
                      "en": "sampling, processing; stereo WAV file, 24-bit / 48 kHz"},
        "cartel": [
            {"fr": "La nostalgie comme matériau de base ;\nL’échantillonnage comme technique ;\nLe traitement comme enrobage ;\nPour « faire du neuf avec du vieux ».",
             "en": "Born of a desire to explore and tell Quebec culture-specific sounds, this piece grew out of it to escape to lands that were unknown to me. While softly slipping between my fingers, it tried to assert itself far from what had formed its basic idea: the need to reappropriate myself my own culture."},
            {"fr": "Y’a comme une petite odeur de boule à mites…", "en": ""},
            {"fr": "Née d’un désir d’explorer des sonorités propres à la culture québécoise, cette pièce a grandi pour fuguer vers des terrains qui m’étaient inconnus.", "en": ""},
        ],
        "note": {"fr": "4e prix, Jeu de temps / Times Play (JTTP) 2018.",
                 "en": "4th prize, Jeu de temps / Times Play (JTTP) 2018."},
        "shown": [{"fr": "Ultrasons, Salle Claude-Champagne, Montréal, avril 2018", "en": "Ultrasons, Salle Claude-Champagne, Montréal, April 2018"},
                  {"fr": "Sound Junction Festival, University of Sheffield, R.-U., avril 2019", "en": "Sound Junction Festival, University of Sheffield, UK, April 2019"},
                  {"fr": "Sélection, Diffrazioni, Firenze Multimedia Festival", "en": "Selection, Diffrazioni, Firenze Multimedia Festival"}],
        "press": [("SONUS (écouter)", "https://sonus.ca/oeuvre/46614--quebecoiseries"), ("JTTP 2018", "https://jttp.sonus.ca/2018/index_fr.html"), ("SoundCloud", "https://soundcloud.com/vincentfillion/quebecoiseries")],
    },
    {
        "id": "tvdf", "title": "TA VIE DANSE FLOUE", "year": "2018", "img": None,
        "format": {"fr": "création théâtrale, 60 min, conception sonore", "en": "theatre creation, 60 min, sound design"},
        "text": {"fr": "Conception sonore pour le théâtre.",
                 "en": "Sound design for the stage."},
        "note": {"fr": "Avec Xavier Ménard.",
                 "en": "With Xavier Ménard."},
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
    "gallery": ["octocosme-s1", "octocosme-v1", "octocosme-3", "octocosme-p1", "octocosme-v3", "octocosme-s3", "octocosme-v2", "octocosme-p2", "octocosme-2"],
    "press_title": {"fr": "presse", "en": "press"},
    "press": [
        ("AN IN", "AN IN IIII, 2024", "https://www.collectifanin.com/an-in-iii-1"),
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
def R(artist, title, year, album, url, art, role, label=None, award=None, track=False):
    # track=True : a single Bandcamp track (its id goes in `album`, the player takes track=)
    return {"artist": artist, "title": title, "year": year, "album": album, "url": url,
            "art": art, "role": role, "label": label, "award": award, "track": track}

MUSIC = {
    "intro": {
        "fr": "guitare, basse, batterie, voix, synthétiseurs et drum machines, échantillonnage, conception sonore, enregistrement, mixage, matriçage, sonorisation",
        "en": "guitar, bass, drums, vocals, synthesizers and drum machines, sampling, sound design, recording, mixing, mastering, live sound",
    },
    "groups": [
        {
            "title": "Le Winston Band",
            "link": "http://lewinstonband.com/",
            "role": {"fr": "Membre fondateur depuis 2012 : guitare, chant, arrangements, production, réalisation, direction technique et de tournée.\nPlus de 600 spectacles au Canada, en Europe et aux États-Unis.",
                     "en": "Founding member since 2012: guitar, vocals, arrangements, production, technical and tour direction.\nOver 600 shows across Canada, Europe and the United States."},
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
                R("Lucky Lex", "Distance", "2020", "1348300601", "https://luckylex.bandcamp.com/track/distance", "3574939686",
                  {"fr": "composition, enregistrement des voix, mixage", "en": "composition, vocal recording, mixing"}, track=True),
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
        "fr": "Je travaille surtout avec des artistes indépendant·e·s et des projets autoproduits.",
        "en": "I mostly work with independent artists and self-released projects.",
    },
    # Each service: a description, then the tools on the same line, then (in italics, second line) the projects.
    "services": [
        {"id": "rec", "name": {"fr": "Enregistrement", "en": "Recording"},
         "desc": {"fr": "Enregistrement à {link} (Montréal, près de Berri-UQAM). Tarifs abordables. Batterie, basse, guitare électrique, voix, synthétiseurs. Plusieurs micros, instruments et outils créatifs à disposition.",
                  "en": "Recording at {link} (Montréal, near Berri-UQAM). Affordable rates. Drums, bass, electric guitar, vocals, synthesizers. Many microphones, instruments and creative tools on hand."},
         "link": ("Méduse Audio", "https://meduseaudio.com/"),
         "tools": {"fr": "Reaper, Ableton Live.", "en": "Reaper, Ableton Live."},
         "credits": {"fr": "", "en": ""}},
        {"id": "mix", "name": {"fr": "Mixage", "en": "Mixing"},
         "desc": {"fr": "Un mix qui sert la chanson et garde ses aspérités.", "en": "A mix that serves the song and keeps its rough edges."},
         "tools": {"fr": "Reaper, Ableton Live, analogique et numérique.", "en": "Reaper, Ableton Live, analog and digital."},
         "credits": {"fr": "pas de signal, possibles, Punir les corps, Folaube, Tribunal.", "en": "pas de signal, possibles, Punir les corps, Folaube, Tribunal."}},
        {"id": "master", "name": {"fr": "Matriçage", "en": "Mastering"},
         "desc": {"fr": "Fort quand il le faut, sans écraser la dynamique.", "en": "Loud when it should be, without crushing the dynamics."},
         "tools": {"fr": "Reaper, Ableton Live.", "en": "Reaper, Ableton Live."},
         "credits": {"fr": "pas de signal, Couleur Dauphin, Folaube, Tribunal, VAPEUR.", "en": "pas de signal, Couleur Dauphin, Folaube, Tribunal, VAPEUR."}},
        {"id": "prod", "name": {"fr": "Réalisation", "en": "Production"},
         "desc": {"fr": "Réalisation d'albums, arrangements et enregistrement.", "en": "Album production, arrangements and recording."},
         "tools": {"fr": "Reaper, Ableton Live.", "en": "Reaper, Ableton Live."},
         "credits": {"fr": "Le Winston Band, pas de signal, possibles.", "en": "Le Winston Band, pas de signal, possibles."}},
        {"id": "sound", "name": {"fr": "Conception sonore", "en": "Sound design"},
         "desc": {"fr": "Pour le théâtre, le musée, l'installation, la vidéo et le multicanal.", "en": "For theatre, museums, installation, video and multichannel."},
         "tools": {"fr": "QLab, Reaper, Max 9, Pure Data.", "en": "QLab, Reaper, Max 9, Pure Data."},
         "credits": {"fr": "Jamais dire jamais, Ta vie danse floue, Pointe-à-Callière (avec Méduse Audio), PLEUREUSES.",
                     "en": "Jamais dire jamais, Ta vie danse floue, Pointe-à-Callière (with Méduse Audio), PLEUREUSES."}},
        {"id": "vj", "name": {"fr": "VJ et visuels live", "en": "VJ and live visuals"},
         "desc": {"fr": "Visuels joués en direct, synchronisés à la musique par OSC et Ableton Link. Projection en dôme possible.",
                  "en": "Visuals played live, synced to the music over OSC and Ableton Link. Dome projection possible."},
         "tools": {"fr": "Palinopsia, Resolume, Adobe Premiere Pro et After Effects.", "en": "Palinopsia, Resolume, Adobe Premiere Pro and After Effects."},
         "credits": {"fr": "TUMULTES, OCTOCOSM[E], Domesicle (SAT).", "en": "TUMULTES, OCTOCOSM[E], Domesicle (SAT)."}},
        {"id": "dev", "name": {"fr": "Développement créatif", "en": "Creative development"},
         "desc": {"fr": "Instruments, installations interactives et outils sur mesure.", "en": "Instruments, interactive installations and custom tools."},
         "tools": {"fr": "C/C++, DSP, WebGL, Electron, Max 9, Pure Data, Claude Code.", "en": "C/C++, DSP, WebGL, Electron, Max 9, Pure Data, Claude Code."},
         "credits": {"fr": "OCTOCOSM[E], Palinopsia, pandore, Filliformes.", "en": "OCTOCOSM[E], Palinopsia, pandore, Filliformes."}},
    ],
    "rates": {
        "fr": "Tarifs sur demande, adaptés aux projets indépendants. Écrivez-moi avec une description du projet et un lien vers vos maquettes.",
        "en": "Rates on request, adapted to independent projects. Write me with a description of the project and a link to your demos.",
    },
    "cta": {"fr": "Démarrer un projet →", "en": "Start a project →"},
    "base": {"fr": "Le studio d'enregistrement et de mixage opère depuis", "en": "The recording and mixing studio operates out of"},
    "base_link": ("Méduse Audio", "https://meduseaudio.com/"),
    "credits_title": {"fr": "quelques mixages et matriçages", "en": "selected mixing and mastering"},
    "credits_more": {"fr": "toute la discographie", "en": "full discography"},
}

# --------------------------------------------------------------------- lab
LAB = {
    "intro": {
        "fr": "Depuis 2026, je conçois des instruments et effets audionumériques sous le nom de Filliformes, et je les partage : tout est libre (open-source) et sur GitHub.<br><i>Appuyez sur les pads pour entendre des exemples de chaque module pour l'Ableton Move.</i>",
        "en": "Since 2026 I have been designing digital audio instruments and effects under the name Filliformes, and sharing them: everything is free (open source) and on GitHub.<br><i>Press the pads to hear examples of each module for Ableton Move.</i>",
    },
    "instruments_title": {"fr": "instruments", "en": "instruments"},
    "pads_title": {"fr": "modules pour l'Ableton Move (Schwung)", "en": "Ableton Move modules (Schwung)"},
    "move_hint": {"fr": "écran, boutons et pages tirés de chaque module · pads : maintenir pour jouer · clavier 1-8, q-i, a-k, z-, · ← → pour changer de module",
                  "en": "screen, knobs and pages taken from each module · pads: hold to play · keyboard 1-8, q-i, a-k, z-, · ← → to change module"},
    "move_ui": {"fr": {"pick": "choisir un module", "notModelled": "non modélisé ici", "punchHint": "4x4 gauche : effets"},
                "en": {"pick": "pick a module", "notModelled": "not modelled here", "punchHint": "left 4x4: effects"}},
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
        "text": {"fr": "Instrument visuel joué en OSC : compositeur à quatre couches de shaders ISF, des dizaines de générateurs et d'effets, sortie NDI/Spout/Syphon, prêt pour le dôme.",
                 "en": "An OSC-played visual instrument: a four-layer ISF shader compositor with dozens of generators and effects, NDI/Spout/Syphon out, dome-ready."},
        "note": {"fr": "Le pendant visuel de pandore et de dataFLOU.",
                 "en": "The visual counterpart of pandore and dataFLOU."},
    },
    {
        "name": "pandore", "tag": "hardware", "repo": "pandore",
        "stack": "LattePanda Mu · C · Linux",
        "text": {"fr": "Plateforme libre de prototypage d'instruments audionumériques autour du LattePanda Mu.",
                 "en": "An open-source platform for prototyping digital audio instruments around the LattePanda Mu."},
        "note": {"fr": "Conçue en résidence chez Artificiel.",
                 "en": "Designed in residency at Artificiel."},
    },
    {
        "name": "datacomposa", "tag": "compositor", "repo": "datacomposa",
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
        "name": "Spatif", "tag": {"fr": "en développement", "en": "in development"}, "repo": None, "pending_repo": "spatif",
        "stack": "C · VBAP / DBAP · SpatGRIS · ASIO, Core Audio, JACK",
        "text": {"fr": "Outil de spatialisation intuitive : il reçoit les canaux des instruments par le réseau et les place et les déplace sur les haut-parleurs d'une salle, avec des gestes nommés dans le vocabulaire de l'écriture électroacoustique.",
                 "en": "An intuitive spatialisation tool: it receives the instruments' channels over the network and places and moves them across a venue's speakers, with gestures named in the vocabulary of electroacoustic writing."},
        "note": {"fr": "Le serveur de spatialisation, de mixage et de matriçage de l'ensemble pandore (PHASMA, RES, ESSAIM).",
                 "en": "The spatialisation, mixing and mastering server of the pandore ensemble (PHASMA, RES, ESSAIM)."},
    },
]

# Ableton Move / Schwung modules. cat: synth | drum | fx | midi | loop
MODULES = [
    ("aphex", "synth", "C", {"fr": "Synthé monophonique hybride Korg MS-10/MS-20 : filtres KORG-35/OTA et baie de raccordement.", "en": "Korg MS-10/MS-20 hybrid mono synth: KORG-35/OTA filters and a patchbay."}),
    ("denis", "synth", "C", {"fr": "Synthé West Coast monophonique inspiré du Serge : matrice de modulation bipolaire, oscillateurs complexes.", "en": "Monophonic West Coast synth inspired by Serge: bipolar modulation matrix, complex oscillators."}),
    ("essaim", "synth", "C", {"fr": "Essaim de 32 oscillateurs rythmiques qui se déclenchent eux-mêmes : FM, filtres SVF, gammes.", "en": "A swarm of 32 self-triggering rhythmic oscillators: FM, SVF filters, scale quantization."}),
    ("dissolver", "fx", "C", {"fr": "Effet spectral : dissout les attaques de l'entrée en une nappe qui garde son spectre, la retient (Freeze) et la renvoie en écho sombre.", "en": "Spectral effect: dissolves the input's attacks into a pad that keeps its spectrum, holds it (Freeze) and returns it as a dark echo."}),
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
    "lede": {"fr": "Artiste pluridisciplinaire basé à Montréal.", "en": "Multidisciplinary artist based in Montréal."},
    "facts": [
        ({"fr": "né", "en": "born"}, {"fr": "Montréal, 1994", "en": "Montréal, 1994"}),
        ({"fr": "vit", "en": "lives"}, {"fr": "Montréal", "en": "Montréal"}),
        ({"fr": "formation", "en": "studies"}, {"fr": "Maîtrise en composition et création sonore, UdeM, dir. Myriam Boucher (2025-2027)\nBac. musiques numériques, UdeM (2014-2018)\nDEC en cinéma et communications, Cégep de Saint-Laurent (2011-2013)", "en": "Master's in composition and sound creation, UdeM, supervised by Myriam Boucher (2025-2027)\nB.Mus. in digital music, UdeM (2014-2018)\nDEC in film and communications, Cégep de Saint-Laurent (2011-2013)"}),
        ({"fr": "groupes", "en": "bands"}, {"fr": "Le Winston Band, possibles, pas de signal", "en": "Le Winston Band, possibles, pas de signal"}),
        ({"fr": "cofondateur", "en": "co-founder"}, {"fr": "l'AN IN et le Studio Michel, Kamouraska (2021) · Jeu formes·ondes (2026)", "en": "AN IN and Studio Michel, Kamouraska (2021) · Jeu formes·ondes (2026)"}),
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
        "fr": "Mixage, matriçage, réalisation, musique originale, conception sonore, VJ, instrument sur mesure ou simple question : écrivez-moi.",
        "en": "Mixing, mastering, production, original music, sound design, VJ, a custom instrument or just a question: write me.",
    },
    "copy": {"fr": "copier", "en": "copy"},
    "copied": {"fr": "copié ✓", "en": "copied ✓"},
    "composer_title": {"fr": "ou composez votre message ici", "en": "or compose your message here"},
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

# ------------------------------------------------------------------- dates
# start / end: "YYYY-MM-DD" or "YYYY-MM" (month only). Sorted automatically, newest first.
# Upcoming = start date on or after the day the site is built.
ANIN = "https://www.collectifanin.com/"
JFO = "https://www.instagram.com/jeuformesondes"
DATES_UI = {
    "title": {"fr": "dates", "en": "dates"},
    "lede": {"fr": "Performances, présentations, résidences, expositions et diffusions.", "en": "Performances, talks, residencies, exhibitions and screenings."},
    "upcoming": {"fr": "à venir et en cours", "en": "upcoming and ongoing"},
    "bands": {"fr": "Je joue aussi régulièrement", "en": "I also play regularly"},
    "bands_link": {"fr": "en spectacle avec Le Winston Band", "en": "on stage with Le Winston Band"},
    "bands_and": {"fr": "et pas de signal", "en": "and pas de signal"},
    "pds_links": [("Instagram", "https://www.instagram.com/pasdesignal____"), ("Facebook", "https://www.facebook.com/p/pas-de-signal-100087411264610/")],
}
DATES = [
    {"start": "2027-01-27", "title": "Jeu formes·ondes",
     "what": {"fr": "jams expérimentaux mensuels, chaque dernier mercredi du mois, 18 h · co-organisation", "en": "monthly experimental jams, every last Wednesday of the month, 6 pm · co-organiser"},
     "where": "La Cale, Montréal", "links": [("Instagram", JFO)]},
    {"start": "2027-01-09", "title": "Domesicle",
     "what": {"fr": "VJ · invité par Myriam Boucher", "en": "VJ · invited by Myriam Boucher"},
     "where": "SAT, Montréal", "links": [("SAT", "https://sat.qc.ca/")]},
    {"start": "2026-06-04", "end": "2027-03-07", "title": "La Grèce des héros. Au temps de Troie",
     "what": {"fr": "exposition · conception sonore pour Méduse Audio (Marc-Olivier Germain)", "en": "exhibition · sound design for Méduse Audio (Marc-Olivier Germain)"},
     "where": "Pointe-à-Callière, Montréal", "links": [("Pointe-à-Callière", "https://pacmusee.qc.ca/fr/expositions/detail/grece-des-heros-temps-de-troie/")]},
    {"start": "2026-11-19", "title": "Fulldome meetup",
     "what": {"fr": "présentation de Palinopsia", "en": "Palinopsia presentation"},
     "where": "SAT, Montréal", "links": []},
    {"start": "2026-11-18", "title": "Jeu formes·ondes #3",
     "what": {"fr": "co-organisation, performance", "en": "co-organiser, performance"},
     "where": "La Cale, Montréal", "links": [("Instagram", "https://www.instagram.com/jeuformesondes/p/Df-IUdplKim/")]},
    {"start": "2026-11-16", "title": "Lundi formes·ondes",
     "what": {"fr": "présentation de Palinopsia", "en": "Palinopsia presentation"},
     "where": "Laboratoire formes·ondes, UdeM", "links": [("LFO", "https://lfo-lab.ca/activites/2026/11/16/lundi-formesondes")]},
    {"start": "2026-11-09", "end": "2026-11-13", "title": "Espaces connectés #3",
     "what": {"fr": "résidence de recherche-expérimentation · co-organisation. Sortie de résidence le jeudi 12 novembre, 17 h à 19 h, suivie d'une discussion avec les artistes.",
              "en": "research-experimentation residency · co-organiser. Open studio Thursday, November 12, 5 to 7 pm, followed by a talk with the artists."},
     "note": {"fr": "Avec Émilie Morin, Nic Bourgeois, Jérémie Martineau, Zakary Collelo, Simon Chioini, Samuel Gendron, Vincent Isabel, France Jobin, Myriam Boucher et Alexandre Burton (Artificiel).",
              "en": "With Émilie Morin, Nic Bourgeois, Jérémie Martineau, Zakary Collelo, Simon Chioini, Samuel Gendron, Vincent Isabel, France Jobin, Myriam Boucher and Alexandre Burton (Artificiel)."},
     "where": "Espace formes·ondes (B-325), Faculté de musique, UdeM",
     "links": [("LFO", "https://lfo-lab.ca/activites/2026/11/12/sortie-de-rsidence-espaces-connects-3"), ("UdeM", "https://calendrier.umontreal.ca/activite/sortie-de-residence-espaces-connectes-3")]},
    {"start": "2026-10-28", "title": "Jeu formes·ondes #2",
     "what": {"fr": "co-organisation, performance", "en": "co-organiser, performance"},
     "where": "La Cale, Montréal", "links": [("LFO", "https://lfo-lab.ca/activites/2026/10/28/jeu-formes-ondes-2")]},
    {"start": "2026-10-16", "end": "2026-10-25", "title": "AN IN 5",
     "what": {"fr": "présentation de KAMOUROPSIE · co-organisation, direction technique", "en": "KAMOUROPSIE · co-organiser, technical director"},
     "where": "Centre d'art de Kamouraska et Maison culturelle Armand-Vaillancourt", "links": [("collectif AN IN", "https://www.collectifanin.com/an-in-iii-1-1")]},
    {"start": "2026-09-30", "title": "Jeu formes·ondes #1",
     "what": {"fr": "première soirée · co-organisation, performance", "en": "first night · co-organiser, performance"},
     "where": "La Cale, Montréal", "links": [("LFO", "https://lfo-lab.ca/activites/2026/9/8/jeu-formes-ondes-jam")]},
    {"start": "2026-08-28", "end": "2026-10-24", "title": "PLEUREUSES",
     "what": {"fr": "exposition, <i>Odes funèbres</i> de Pier-Luc Lussier et Joël Nadeau-Gauthier · mixage, matriçage, mapping vidéo", "en": "exhibition, <i>Odes funèbres</i> by Pier-Luc Lussier and Joël Nadeau-Gauthier · mixing, mastering, video mapping"},
     "where": "Maison culturelle Armand-Vaillancourt, Saint-André-de-Kamouraska", "links": [("Culture BSL", "https://www.culturebsl.ca/pleureuses-une-exposition-dart-et-darchitecture-sur-la-documentation-et-la-disparition-du-patrimoine-bati-au-quebec/")]},
    {"start": "2026-06-14", "title": "Juin Génératif",
     "what": {"fr": "conférence, 13 h : « Vers une plateforme modulaire de développement d'instruments embarqués »", "en": "talk, 1 pm: “Towards a modular platform for embedded instrument development”"},
     "note": {"fr": "Présentation de l'environnement FLOU : un terrain de jeu de création d'instruments audionumériques basé sur une carte porteuse conçue pour le LattePanda Mu (pandore). Le design électronique et firmware et l'intégration du protocole dataFLOU (anti-mapper simplexe) font émerger une topologie paramétrique qui permet le jam en temps réel.",
              "en": "Presenting the FLOU environment: a playground for building digital audio instruments around a carrier board designed for the LattePanda Mu (pandore). The electronics and firmware design and the dataFLOU protocol (a simplex anti-mapper) give rise to a parametric topology for real-time jamming."},
     "where": "Studio Artificiel, Montréal", "links": [("Artificiel", "https://artificiel.org/juin")]},
    {"start": "2026-06-13", "title": "COSME[S]",
     "what": {"fr": "nouvelle performance autour d'OCTOCOSM[E] et de datacomposa, un logiciel de composition OSC", "en": "new performance around OCTOCOSM[E] and datacomposa, an OSC composition tool"},
     "where": "Studio Artificiel (Juin Génératif), Montréal", "links": [("Artificiel", "https://artificiel.org/juin"), ("Instagram", "https://www.instagram.com/reels/DZx3Kifu6AR/")]},
    {"start": "2025-10-07", "end": "2025-10-25", "title": "Jamais dire jamais",
     "what": {"fr": "création théâtrale · compositeur sonore", "en": "theatre creation · sound composer"},
     "where": "Théâtre Aux Écuries, Montréal", "links": [("Aux Écuries", "https://auxecuries.com/evenements/jamais-dire-jamais/")]},
    {"start": "2024-02-01", "end": "2024-02-11", "title": "OCTOCOSM[E]",
     "what": {"fr": "première de l'instrument-installation", "en": "premiere of the instrument-installation"},
     "where": "25e Mois Multi, Québec", "links": [("Mois Multi", "https://moismulti.org/programmation/octocosme/")]},
    {"start": "2023-02-25", "title": "OCTOCOSM[E], prototype",
     "what": {"fr": "présentation du prototype, Jam 360 (XN Québec)", "en": "prototype presentation, Jam 360 (XN Québec)"},
     "where": "Mois Multi, Québec", "links": [("XN Québec", "https://www.xnquebec.co/lesnouvelles/jam-360-loctocosme-un-instrument-installation-invente/")]},
    {"start": "2019-06-12", "title": "TUMULTES",
     "what": {"fr": "création, performance audiovisuelle avec Xavier Ménard", "en": "premiere, audiovisual performance with Xavier Ménard"},
     "where": "Suoni Per Il Popolo, Montréal", "links": [("Codes d'accès", "https://codesdacces.org/evenement/tumultes/?portfolioCats=29")]},
    {"start": "2019-04", "title": "Québécoiseries",
     "what": {"fr": "diffusion", "en": "screening"},
     "where": "Sound Junction Festival, University of Sheffield (R.-U.)", "links": []},
    {"start": "2018-11", "title": "Corollaire", "what": {"fr": "diffusion", "en": "screening"}, "where": "EviMus Festival, Sarrebruck (Allemagne)", "links": [("EviMus", "https://evimus.de/programm-2018/")]},
    {"start": "2018-08", "title": "Densifications & Stridulations", "what": {"fr": "diffusion, projet UNPOP", "en": "screening, UNPOP project"}, "where": "Burning Man, Black Rock City (Nevada)", "links": [("UNPOP", "http://unpopularmusic.camp/")]},
    {"start": "2018-08", "title": "Corollaire", "what": {"fr": "diffusion, Grande rencontre des arts médiatiques", "en": "screening, Grande rencontre des arts médiatiques"}, "where": "Les Percéides, Percé", "links": []},
    {"start": "2018-07", "title": "Ta vie danse floue", "what": {"fr": "conception sonore", "en": "sound design"}, "where": "ZH Festival, Maison de la culture Maisonneuve, Montréal", "links": []},
    {"start": "2018-06", "title": "Ta vie danse floue", "what": {"fr": "conception sonore", "en": "sound design"}, "where": "Festival Saint-Ambroise Fringe, Théâtre La Chapelle, Montréal", "links": []},
    {"start": "2018-04", "title": "Québécoiseries", "what": {"fr": "diffusion · 4e prix JTTP 2018", "en": "screening · 4th prize JTTP 2018"}, "where": "Ultrasons, Salle Claude-Champagne, Montréal", "links": []},
    {"start": "2018-03", "title": "Corollaire", "what": {"fr": "diffusion", "en": "screening"}, "where": "Seeing Sound Symposium, Bath Spa University (R.-U.)", "links": []},
    {"start": "2017-04", "title": "Densifications & Stridulations", "what": {"fr": "création, pièces octophoniques", "en": "premiere, octophonic pieces"}, "where": "Ultrasons, Salle Claude-Champagne, Montréal", "links": []},
]

# ------------------------------------------------------------------ mentions
# Every time one of these names appears in the site's text, it becomes a link.
# Target: a web address, or "page:<id>" (the work's page on this site),
# "row:<id>" (its line on the projects page), "lab" (the lab page).
# Names are matched exactly (capitals count). Add a line to link a new name.
GH = "https://github.com/filliformes/"
MENTIONS = [
    # bands
    (["Le Winston Band", "Winston Band"], "http://lewinstonband.com/"),
    (["pas de signal", "Pas de signal"], "https://pasdesignal.bandcamp.com/"),
    (["possibles"], "https://possibles.bandcamp.com/"),
    (["Punir les corps"], "https://punirlescorps.bandcamp.com/"),
    (["VAPEUR"], "https://vapeur.bandcamp.com/"),
    (["Lucky Lex"], "https://luckylex.bandcamp.com/"),
    (["Couleur Dauphin"], "https://couleurdauphin.bandcamp.com/"),
    (["Folaube"], "https://folaube.bandcamp.com/"),
    (["Tribunal"], "https://tribunal.bandcamp.com/"),
    # instruments and tools
    (["Palinopsia"], GH + "palinopsia"),
    (["pandore", "Pandore"], GH + "pandore"),
    (["datacomposa"], GH + "datacomposa"),
    (["RECORDA"], GH + "recorda-manual"),
    (["Spatif"], "lab"),
    (["RES", "PHASMA", "ESSAIM"], GH + "impressions"),
    (["Filliformes"], "https://github.com/filliformes"),
    # works with their own page
    (["OCTOCOSM[E]", "Octocosm[e]"], "page:octocosme"),
    (["COSME[S]"], "page:cosmes"),
    (["KAMOUROPSIE", "Kamouropsie"], "page:kamouropsie"),
    (["ESPOIR"], "page:espoir"),
    (["TUMULTES", "Tumultes"], "page:tumultes"),
    (["COROLLAIRE", "Corollaire"], "page:corollaire"),
    (["QUÉBÉCOISERIES", "Québécoiseries"], "page:quebecoiseries"),
    (["ENSEMBLE D'OSCILLATEURS", "Ensemble d'oscillateurs"], "page:ensemble"),
    # projects listed on the projects page
    (["IMPRESSION[S]"], "row:impressions"),
    (["LA GRÈCE DES HÉROS. AU TEMPS DE TROIE", "La Grèce des héros. Au temps de Troie", "La Grèce des héros"], "row:troie"),
    (["ONIRARIUM"], "row:onirarium"),
    (["COLLECTIF AN IN", "collectif AN IN", "AN IN"], "row:anin"),
    (["STUDIO MICHEL", "Studio Michel"], "row:michel"),
    (["JEU FORMES·ONDES", "Jeu formes·ondes"], "row:jfo"),
    (["PLEUREUSES"], "row:pleureuses"),
    (["JAMAIS DIRE JAMAIS", "Jamais dire jamais"], "row:jamais"),
    (["TA VIE DANSE FLOUE", "Ta vie danse floue"], "row:tvdf"),
    (["DENSIFICATIONS & STRIDULATIONS", "Densifications & Stridulations", "Densifications"], "row:densifications"),
    # studio
    (["Méduse Audio"], "https://meduseaudio.com/"),
]
