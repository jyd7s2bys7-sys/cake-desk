"""Hier pas je al je teksten en gegevens aan. Gebruikt door main.py en build_static.py.

Na elke wijziging: de pagina in je browser verversen (lokaal) of `python build_static.py` draaien.
Let op: de teksten hieronder zijn een eerste opzet. Vervang ze door je eigen definitieve teksten.
"""

SITE = {
    "name": "C.A.K.E.",
    "full_name": "Central Asia & Caucasus Expert",
    "tagline": "Local insight for companies expanding into Central Asia and the Caucasus.",
    "keywords": [
        "Market Research",
        "Leads, Matchmaking & Deals",
        "Local Administrative Support",
        "Investment Matchmaking",
    ],
    "domain": "cake-desk.com",  # zonder https:// (voor GitHub Pages / CNAME)
    "year": 2026,
    # --- Contactgegevens ---
    "contact_name": "Belle Dorhout Mees",
    "email": "b.j.dorhoutmees@gmail.com",
    "whatsapp": "31636165632",   # alleen cijfers met landcode
    "phone": "+995 505053458",
    "linkedin": "https://www.linkedin.com/in/belle-dorhout-mees-454634155/",
    "about": [
        "Expanding abroad takes more than finding a customer. It means market research, "
        "trustworthy local partners, legal and tax knowledge and the right registrations.",
        "C.A.K.E. brings these pieces together from Tbilisi, so your company can enter "
        "Central Asia and the Caucasus with confidence.",
    ],
    "services": [
        {
            "title": "Market Research",
            "text": "Desk and field research on markets, competitors and regulation, "
                    "carried out together with our partner TBSC Consultancy.",
            "link": {"label": "tbsc.ge", "url": "https://tbsc.ge"},
        },
        {
            "title": "Leads, Matchmaking & Deals",
            "text": "Introductions to vetted local buyers, distributors and partners, "
                    "and support until the deal is closed.",
        },
        {
            "title": "Local Administrative Support",
            "text": "Company registration, legal and tax set-up and translators, "
                    "arranged through trusted local specialists.",
        },
        {
            "title": "Investment Matchmaking",
            "text": "Connecting investors with projects and companies across the region.",
        },
    ],
    # Nummers horen bij de nummers op de kaart (map.svg)
    "cities": [
        "Tbilisi", "Yerevan", "Baku", "Ashgabat", "Tashkent",
        "Dushanbe", "Bishkek", "Almaty", "Astana",
    ],

    # ------------------------------------------------------------------
    # PAGINA "ABOUT ME"
    # Foto vervangen: zet je eigen foto in static/images/ onder dezelfde naam (belle.jpg),
    # bij voorkeur staand (3:4) en onder ongeveer 500 KB.
    # ------------------------------------------------------------------
    "about_page": {
        "kicker": "About me",
        "heading": "The person behind C.A.K.E.",
        "intro": "Dutch business developer, based in Tbilisi, with a background in "
                 "Central Asia.",
        "photo": "/static/images/belle.jpg",
        "photo_alt": "Portrait of Belle Dorhout Mees",
        "bio": [
            "I\u2019m Belle Dorhout Mees, a Dutch business developer based in Tbilisi. "
            "I help companies find their way into Central Asia and the Caucasus.",
            "Before starting C.A.K.E. I worked as Business Development Manager at the "
            "Benelux Chamber of Commerce in Kazakhstan and managed a Ukrainian refugee "
            "center in The Netherlands. ",
            "My studies in Philosophy (University of Amsterdam) and in Eastern "
            "European languages and cultures (University of Groningen) taught me to ask "
            "the right questions and to read a region on its own terms.",
        ],
        "facts": [
            ("Based in", "Tbilisi, Georgia"),
            ("Languages", "Dutch, English, Russian, French"),
            ("Background", "Business development, sales and market entry"),
            ("Education", "MA Philosophy, University of Amsterdam; BA Philosophy and BA European Languages and Cultures, University of Groningen"),
        ],
    },

    # ------------------------------------------------------------------
    # PAGINA "MEDIA & REFERENCES"
    # Laat een lijst leeg ([]) als je nog niets hebt: de pagina toont dan 'Coming soon'.
    # Voeg alleen echte vermeldingen en referenties toe, met toestemming van de persoon.
    # ------------------------------------------------------------------
    "media_page": {
        "kicker": "In the media & references",
        "heading": "Read more about me",
        "intro": "Where my work has been featured, and the people and organisations "
                 "I work with.",
        # Elke vermelding: outlet, title, url, date (date mag je weglaten)
        "media": [
            "Interview": "We Project Media", "Inspiring People": "Dutch expat on moving to Kazakhstan and why she decided to foster business between two countries",
            "https://weproject.media/en/articles/detail/dutch-expat-on-moving-to-kazakhstan-and-why-she-decided-to-foster-business-between-two-countries/", "date": "16-10-2024",
            # {"outlet": "Naam van het medium", "title": "Titel van het artikel",
            #  "url": "https://...", "date": "March 2026"},
         
        ],
        # Elke referentie: name, role, url (optioneel), quote (optioneel)
        "references": [
            {
                "name": "TBSC Consultancy",
                "role": "Research partner",
                "url": "https://tbsc.ge",
                "quote": "",
            },
            # {"name": "Naam bedrijf of persoon", "role": "Client",
            #  "url": "https://...", "quote": "Een korte, door hen goedgekeurde quote."},
        ],
    },
}

# Pagina's. path = webadres, template = bestand in templates/,
# file = uitvoerbestand bij de statische export
PAGES = [
    {"path": "/", "template": "index.html", "file": "index.html", "title": "Home"},
    {"path": "/about", "template": "about.html", "file": "about/index.html",
     "title": "About me",
     "description": "About Belle Dorhout Mees, founder of C.A.K.E."},
    {"path": "/media", "template": "media.html", "file": "media/index.html",
     "title": "Media & references",
     "description": "C.A.K.E. in the media, plus clients and partners."},
]
