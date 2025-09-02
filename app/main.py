from fastapi import FastAPI ,Response ,status, HTTPException ,Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import pyodbc
import time
from . import models,utils,schemas
from .database import engine, Base, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from . routers import user,post,auth,vote
from fastapi.middleware.cors import CORSMiddleware



Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

   
class Post(BaseModel):
    Singer:str
    Song:str
    Published:bool = True
    

my_posts = [{"Singer":"Kishor Kumar","Song":"Pal Pal Dil Ke Paas","id":1},
            {"Singer":"Lata Mangeshkar","Song":"Lag Ja Gale","id":2}]

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p
        
def find_index_post(id):
    for i,p in enumerate(my_posts):
        if p['id'] == id :
            return i
        # If it finds a post whose "id" matches the input id, it returns the index position in the list.

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return{"message": "Hello World"}

