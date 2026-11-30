from fastapi import APIRouter,FastAPI,Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from Models.Note import Note
from config.db import client
from schemas.Note import noteConvert

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = client.notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id": str(doc["_id"]),
            "title":doc["title"],
            "desc":doc["desc"],
            "important":doc["important"]
        })
    return templates.TemplateResponse(request=request, name="item.html", context={"newDocs": newDocs})

@router.post("/",response_class=HTMLResponse)
async def add_note(request: Request):
    form = await request.form()
    data = dict(form)
    client.notes.notes.insert_one(data)
    return RedirectResponse(url="/", status_code=303)

@router.get("/delpage.html", response_class=HTMLResponse)
async def read_item(request: Request):
    return templates.TemplateResponse(request=request, name="delpage.html")

@router.post("/delpage.html", response_class=HTMLResponse)
async def del_item(request: Request):
    form = await request.form()
    data = dict(form)
    print(data)
    client.notes.notes.delete_one(data)
    return RedirectResponse(url="/delpage.html", status_code=303)