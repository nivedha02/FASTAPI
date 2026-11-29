from random import randrange
from typing import Optional

from fastapi import FastAPI,Body, Response,status , HTTPException , Depends
from pydantic import BaseModel

import time

from . import models
from  .Database import engine , get_db
from sqlalchemy.orm import Session

models.Base.metadata.create_all(bind=engine)
app=FastAPI()

#From pydantic import BaseModel to create a model for the post - which is used to compare the data sent by the user to the model and validate it. If the data is not valid, it will return an error message.
#Optional is from typing module which is used to make the rating field optional. If the user does not provide a rating, it will be set to None.
class Post(BaseModel):
    title:str
    description:str
    published:bool=True

@app.get("/sqlalchemy")
def test_posts(db: Session = Depends(get_db)):
    posts=db.query(models.Post)
    print(posts)
    return{"data": "sucessfull"}

@app.get("/posts")
def get_posts(db: Session = Depends(get_db)):
    posts=db.query(models.Post).all()
    return{"data": posts}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(post: Post,db: Session = Depends(get_db)):
    new_post = models.Post(title=post.title,content=post.description,published=post.published)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return{"data":new_post}


