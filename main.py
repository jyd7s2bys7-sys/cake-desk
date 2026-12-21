from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from site_config import PAGES, SITE

BASE = Path(__file__).parent

app = FastAPI(docs_url=None, redoc_url=None)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=BASE / "templates")


def make_view(page: dict):
    def view(request: Request):
        return templates.TemplateResponse(
            request=request,
            name=page["template"],
            context={"site": SITE, "page": page, "nav": PAGES},
        )

    return view


# Voor elke pagina in site_config.py wordt automatisch een route aangemaakt.
for page in PAGES:
    app.add_api_route(
        page["path"], make_view(page), methods=["GET"], response_class=HTMLResponse
    )
