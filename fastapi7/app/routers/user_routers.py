from fastapi import APIRouter, HTTPException, Depends, status, responses
from app.database.database import get_db
from app.models import users
from app.schemas.user_schemas import Users, UserOut
from sqlalchemy.orm import Session
from app.utils import hash
from app.oauth2 import get_current_user

router = APIRouter(prefix="/v1", tags=["Users"])

@router.post("/createuser", status_code=status.HTTP_201_CREATED,response_model=UserOut)
def create_post(user : Users, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    hashed_password = hash(user.password)
    user.password = hashed_password
    new_user = users.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/users",response_model=list[UserOut])
def get_users(db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    all_users=db.query(users.User).all()
    return all_users

@router.get("/users/{id}",response_model=UserOut)
def users_id(id : int, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    users_by_id = db.query(users.User).filter(users.User.id ==id).first()
    if not users_by_id:
        raise HTTPException(status_code=404, detail=f"user id :{id} not found may be deleted or not created")
    return users_by_id

@router.delete("/users/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id : int, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    delete_users = db.query(users.User).filter(users.User.id == id)
    if delete_users.first() == None:
        raise HTTPException(status_code=404, detail=f"user id :{id} not found may be deleted or not created")
    delete_users.delete(synchronize_session=False)
    db.commit()
    return delete_users

@router.put("/users/{id}",response_model=UserOut)
def update_user(id : int, user : Users, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    hashed_password = hash(user.password)
    user.password = hashed_password
    update_users = db.query(users.User).filter(users.User.id == id)
    if update_users.first() == None:
        raise HTTPException(status_code=404, detail=f"user id :{id} not found may be deleted or not created")
    update_users.update(user.dict(),synchronize_session=False)
    db.commit()
    return update_users.first()