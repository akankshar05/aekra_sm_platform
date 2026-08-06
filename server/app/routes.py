from fastapi import APIRouter, HTTPException
from .models import FollowRequest, UserCreate, UserLogin
from .storage import followers, following, users

router = APIRouter()


@router.post("/signup")
def signup(payload: UserCreate):
    if payload.email in users:
        raise HTTPException(status_code=400, detail="User already exists")
    users[payload.email] = {"email": payload.email, "password": payload.password}
    return {"message": "User created successfully"}


@router.post("/login")
def login(payload: UserLogin):
    user = users.get(payload.email)
    if not user or user["password"] != payload.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful"}


@router.post("/follow")
def follow_user(payload: FollowRequest):
    followers.setdefault(payload.following_id, set()).add(payload.follower_id)
    following.setdefault(payload.follower_id, set()).add(payload.following_id)

    return {"message": "followed"}


@router.post("/unfollow")
def unfollow_user(payload: FollowRequest):
    followers.get(payload.following_id, set()).discard(payload.follower_id)
    following.get(payload.follower_id, set()).discard(payload.following_id)

    return {"message": "unfollowed"}


@router.get("/followers/{user_id}")
def get_followers(user_id: str):
    return {"followers": list(followers.get(user_id, []))}


@router.get("/following/{user_id}")
def get_following(user_id: str):
    return {"following": list(following.get(user_id, []))}
