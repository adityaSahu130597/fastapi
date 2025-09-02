from fastapi import FastAPI ,Response ,status, HTTPException ,Depends,APIRouter
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import pyodbc
import time
from .. import models,utils,schemas ,oauth2
from ..database import engine, Base, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text,func
from typing import List







router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/",response_model=List[schemas.PostOut])
def get_posts(
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
    Limit: int = 10,
    skip: int = 0,
    search: Optional[str]=""
):
    # cursor.execute("""
    #                 SELECT id, Singer, Song, Published, CAST(created_at AS datetime) AS created_at 
    #                 FROM posts;
    #             """)
    # # Get column names from cursor
    # columns = [col[0] for col in cursor.description]
    
    # # Convert each row to a dict
    # posts = [dict(zip(columns, row)) for row in cursor.fetchall()]
    # posts = cursor.fetchall()
       posts = (
        db.query(models.Post)
        .filter(models.Post.owner_id == current_user.id)              # filter by owner
        .filter(models.Post.Singer.contains(search))                    # filter by Song
        .order_by(models.Post.id)                                     # required for MSSQL OFFSET/FETCH
        .limit(Limit)
        .offset(skip)
        .all()

        
    )
       results = (
    db.query(
        models.Post,
        func.count(models.Vote.post_id).label("votes")
    )
    .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
    .group_by(models.Post)
    .filter(models.Post.Singer.contains(search))
    .order_by(models.Post.id.desc())   # ✅ MSSQL needs ORDER BY
    .limit(Limit)
    .offset(skip)
    .all()
       )
       return results 

# @app.get("/posts/{id}")
# def get_post(id: int,response:Response):
#     post = find_post(id)
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"post with id: {id} was not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # # For showing status 404 we do above code other wise 200 is shown
#         # return {'message':f"post with id: {id} was not found"}
#     return("post_detail", post)

@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):


    post = (
    db.query(
        models.Post,
        func.count(models.Vote.post_id).label("votes")
    )
    .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
    .group_by(
        models.Post.id,
        models.Post.Singer,
        models.Post.Song,
        models.Post.Published,
        models.Post.created_at,
        models.Post.owner_id
    )
    .filter(models.Post.id == id)
    .first()
)

    # cursor.execute("""
    # SELECT id, Singer, Song, Published, CAST(created_at AS DATETIME) AS created_at
    # FROM posts
    # WHERE id = ?
    # """, (id,))
    # post = cursor.fetchone()
    
    # post = db.query(models.Post).filter(models.Post.id == id).first()
    # post = db.query(
    #     models.Post,
    #     func.count(models.Vote.post_id).label("votes")
    # ).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id: {id} was not found")
    post_obj, votes = post

    if post_obj.owner_id != current_user.id:
     raise HTTPException(status_code=403, detail="Not authorized")

    return post
    # if post.owner_id != current_user.id:
    #     raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Authorized to perform the action")

    # return  post

# Without response_model → You’re fully responsible for shaping and validating response.

# With response_model → FastAPI double-checks your work and documents it automatically.

# @app.post("/posts",status_code=status.HTTP_201_CREATED)
# def crete_posts(post:Post):
#     post_dict = post.dict()
#     #  A Post object is not a plain dictionary.
#     # .dict() converts the Pydantic model → Python dictionary.
#     post_dict['id']= randrange(0,1000000)
#     # Adds a new key "id" with a random integer between 0 and 999999.
#     my_posts.append(post_dict)
#     return{"data":post_dict}

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def crete_posts(post: schemas.PostCreate , db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute("""
    #     INSERT INTO posts (Singer, Song, Published)
    #     OUTPUT INSERTED.id, INSERTED.Singer, INSERTED.Song, INSERTED.Published,
    #            CAST(INSERTED.created_at AS DATETIME) AS created_at
    #     VALUES (?, ?, ?)
    # """, (post.Singer, post.Song, post.Published))
    # # As our table already have (created_at DATETIME DEFAULT GETDATE())
    # row = cursor.fetchone()
    # conn.commit()

    # # Convert tuple to dict
    # columns = [col[0] for col in cursor.description]
    # new_post = dict(zip(columns, row))
    # new_post = models.Post(Singer = post.Singer , Song=post.Song , Published = post.Published)
    
    new_post = models.Post(owner_id = current_user.id,
        **post.dict()
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int ,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
   
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'post with id: {id} does not found')
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Authorized to perform the action")
    
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
 # we just use the above line of code so our return will not return any thing back to the web browser

@router.put("/{id}",response_model=schemas.Post)
def update_post(id : int,updated_post:schemas.PostCreate ,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post eith id:{id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Authorized to perform the action")
    
    
    post_query.update(updated_post.dict(),synchronize_session=False)
    db.commit()
    return post_query.first()



