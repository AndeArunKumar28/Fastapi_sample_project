from fastapi import APIRouter, HTTPException, Depends, status
from app.database.database import get_db
from app.models import posts
from app.schemas.post_schemas import Posts
from app.oauth2 import get_current_user
from sqlalchemy.orm import Session

router = APIRouter(prefix="/secured", tags=["Posts"])

@router.post("/createpost", status_code=status.HTTP_201_CREATED)
def create_post(post : Posts, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    new_post = posts.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {"message": new_post}

@router.get("/posts")
def get_posts(db : Session = Depends(get_db), get_current_user: int = Depends(get_current_user)):
    all_posts = db.query(posts.Post).all()
    return {"message": all_posts}

@router.get("/posts/{id}")
def posts_id(id : int, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    posts_by_id = db.query(posts.Post).filter(posts.Post.id == id).first()
    if not posts_by_id:
        raise HTTPException(status_code=404,detail=f"post id: {id} not found may be deleted or not created")
    return {"message": posts_by_id}

@router.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def post_delete(id : int, db : Session = Depends(get_db), get_current_user: int = Depends(get_current_user)):
    delete_posts = db.query(posts.Post).filter(posts.Post.id == id)
    if delete_posts.first() == None:
        raise HTTPException(status_code=404, detail=f"post id: {id} not found may be deleted or not created")
    delete_posts.delete(synchronize_session=False)
    db.commit()
    return {"message": delete_posts}

@router.put("/posts/{id}")
def update_post(id : int, post : Posts, db : Session = Depends(get_db), get_current_user : int = Depends(get_current_user)):
    update_posts = db.query(posts.Post).filter(posts.Post.id == id)
    if update_posts.first() == None:
        raise HTTPException(status_code=404, detail=f"post id: {id} not found may be deleted or not created")
    update_posts.update(post.dict(),synchronize_session=False)
    db.commit()
    return {"message": update_posts.first()}