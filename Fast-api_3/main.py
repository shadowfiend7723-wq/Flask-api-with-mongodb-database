from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pymongo import MongoClient
from fastapi import Form
app= FastAPI()
templates= Jinja2Templates(directory="Templates")

client= MongoClient("mongodb://localhost:27017/")
db= client["new_db"]
collection= db["datam"]

@app.get("/", response_class= HTMLResponse)
async def index(request: Request):
    context = {"request": request}
    return templates.TemplateResponse("index.html", context)

@app.post("/post-data/", response_class= HTMLResponse)
async def post_data(
    request: Request,
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...)

):
    item= {"name": name, "description": description, "price": price}
    collection.insert_one(item)

    return templates.TemplateResponse("index.html", {"request": request, "message": "Item inserted successfully!"})                                                             

@app.get("/show-data", response_class= HTMLResponse)
async def show_data(request: Request):
    items = list(collection.find())
    for item in items:
        item["_id"] = str(item["_id"]) 
    return templates.TemplateResponse("showdata.html", {"request": request, "items": items})


