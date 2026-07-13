from fastapi import APIRouter,Depends,HTTPException,UploadFile,File
from sqlalchemy.orm import Session
from blog_api.database import get_db
from blog_api.models import Blog,User
from blog_api.schemas import BlogCreate,BlogUpdate
from blog_api.auth import (hash_password,verify_password,create_access_token,current_user)

router = APIRouter(prefix="/blog",tags=["Blogs"])

@router.post("/")
def create_blog(
    blog: BlogCreate,
    db: Session = Depends(get_db),
    user = Depends(current_user)
):
    new_blog = Blog(
        title=blog.title,
        content=blog.content,
        user_id=user.id
    )

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    return new_blog


@router.get("/")
def get_all_blogs(db: Session = Depends(get_db)):
    blogs = db.query(Blog).all()
    return blogs


@router.get("/{blog_id}")
def get_single_blog(
    blog_id: int,
    db: Session = Depends(get_db)
):
    blog = db.query(Blog).filter(Blog.id == blog_id).first()

    if not blog:
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    return blog


@router.put("/{blog_id}")
def update_blog(
    blog_id: int,
    blog: BlogUpdate,
    db: Session = Depends(get_db),
    user = Depends(current_user)
):
    existing_blog = db.query(Blog).filter(Blog.id == blog_id).first()

    if not existing_blog:
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    if existing_blog.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="You cannot edit this blog"
        )

    existing_blog.title = blog.title
    existing_blog.content = blog.content

    db.commit()
    db.refresh(existing_blog)

    return existing_blog


@router.delete("/{blog_id}")
def delete_blog(
    blog_id: int,
    db: Session = Depends(get_db),
    user = Depends(current_user)
):
    blog = db.query(Blog).filter(Blog.id == blog_id).first()

    if not blog:
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    if blog.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="You cannot delete this blog"
        )

    db.delete(blog)
    db.commit()

    return {
        "message": "Blog deleted successfully"
    }

@router.post("/{blog_id}/upload-image")
def upload_image(
    blog_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(current_user)
):
    blog = db.query(Blog).filter(Blog.id == blog_id).first()

    if not blog:
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    if blog.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You cannot upload image"
        )

    if image.content_type not in [
        "image/png",
        "image/jpeg"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Invalid image"
        )

    filename = image.filename

    with open(f"uploads/{filename}", "wb") as buffer:
        buffer.write(image.file.read())

    blog.image = f"uploads/{filename}"
    db.commit()

    return {
        "message": "picture uploaded successfully"
    }