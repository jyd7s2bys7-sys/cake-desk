# C.A.K.E. website (Python + FastAPI, gratis gehost)

Eén pagina in dezelfde opzet als je Netlify-proefsite, maar volledig van jou:
Python, Jinja2-templates en gewone CSS. Geen Netlify, geen extra programma's.

## Mappen
```
site_config.py        <- hier staan je teksten, contactgegevens en domein
templates/base.html   <- gedeelde layout (menu, klokjes, footer)
templates/index.html  <- de pagina zelf (hero, About, Services, Contact, kaart)
static/style.css      <- kleuren en lettertypen
static/app.js         <- klokjes NL/GE en zoomen op de kaart
static/images/        <- je foto's en map.svg
main.py               <- FastAPI-server voor lokaal bekijken
build_static.py       <- maakt gewone HTML in dist/ om gratis te hosten
```

## 1. Lokaal bekijken
```
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000 . Pas je tekst aan in `site_config.py` en ververs de pagina.

## 2. Gratis online met je eigen domein (GitHub Pages)
FastAPI heeft een server nodig, GitHub Pages niet. Daarom zet `build_static.py` de site om
naar gewone bestanden in `dist/`. De workflow in `.github/workflows/deploy.yml` doet dat
automatisch bij elke push.

1. Zet `"domain"` in `site_config.py` op je domeinnaam (zonder https://).
2. Maak een repository op GitHub, zet deze map erin en push naar `main`.
3. Repository > Settings > Pages > Source: **GitHub Actions**.
4. Bij je domeinregistrar:
   - kale domeinnaam: vier A-records naar `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153`
   - `www`: een CNAME naar `<jouw-gebruikersnaam>.github.io`
5. Settings > Pages: vul je domein in en vink **Enforce HTTPS** aan (kan even duren).

Handmatig bouwen kan ook: `python build_static.py`, daarna staat alles in `dist/`.
