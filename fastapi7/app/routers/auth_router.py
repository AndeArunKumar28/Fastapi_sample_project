from fastapi import APIRouter, HTTPException, Depends, status
from app.database.database import get_db
from app.models import users
from sqlalchemy.orm import Session
from app.utils import verify
from app.schemas.login_schemas import UserLogin
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from app import oauth2
from app.oauth2 import get_current_user


router = APIRouter(prefix="/v1", tags=["Authentication"])

@router.post("/userlogin", status_code=status.HTTP_201_CREATED)
def create_user(user : OAuth2PasswordRequestForm = Depends(), db : Session = Depends(get_db), get_current_user : int=Depends(get_current_user)):
    user_login = db.query(users.User).filter(users.User.email == user.username).first()
    if not user_login:
        raise HTTPException(status_code=403, detail=f"Invalid Credentials")
    if not verify(user.password, user_login.password):
        raise HTTPException(status_code=403, detail=f"Ivalid Credentials")
    return {"message": "user logged in successfull"}


@router.get("/activetoken")
def active_tokens():
    access_token=oauth2.create_access_token(data={"user_id":"user_login.id"})
    return {"access_token": access_token, "token-type": "bearer"}