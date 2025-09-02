from pydantic import BaseModel,EmailStr,conint
from datetime import datetime
from typing import Optional

# Base schema - shared fields
class PostBase(BaseModel):
    Singer: str
    Song: str
    Published: bool = True   # default value

# Schema for creating a post
class PostCreate(PostBase):
    pass

# Schema for updating a post (can reuse PostCreate)
class PostUpdate(PostBase):
    pass

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut (BaseModel):
    id : int
    email : EmailStr
    created_at: datetime
    class Config:
        orm_mode = True



# Schema for returning a post (with id)
class Post(PostBase):
    id: int
    created_at: datetime
    owner_id : int
    owner : UserOut
    class Config:
        orm_mode = True   # ✅ lets FastAPI read SQLAlchemy objects

class PostOut(BaseModel):
    Post : Post
    votes: int

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    email: EmailStr
    password : str        

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[int]        


class Vote(BaseModel):
    post_id:int
    dir: conint(le=1) # type: ignore