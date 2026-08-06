from pydantic import BaseModel, EmailStr


class FollowRequest(BaseModel):
    follower_id: str
    following_id: str


class UserCreate(BaseModel):
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str
