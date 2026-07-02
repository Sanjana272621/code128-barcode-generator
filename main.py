from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel

from encode import construct_barcode
from svg_render import render_svg_string

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


class BarcodeRequest(BaseModel):
    text: str
    code_set: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/generate")
async def generate(req: BarcodeRequest):

    values = construct_barcode(req.text, req.code_set)

    svg = render_svg_string([values])

    return {
        "svg": svg
    }