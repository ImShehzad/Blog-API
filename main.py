from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models, schemas
from auth import create_access_token, verify_token

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

# DataBase Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# login API
@app.post("/login")
def login():
    return {
        "access_token": create_access_token({"user": "admin"}),
        "token_type": "bearer"
    }

# home route
@app.get("/")
def home():
    return {"message": "Blog API Started"}

# Blog Create (FIXED: Removed parentheses from verify_token)
@app.post("/blogs", response_model=schemas.blogResponse, status_code=status.HTTP_201_CREATED)
def create_blog(blog: schemas.blogCreate, db: Session = Depends(get_db), user=Depends(verify_token)):
    new_blog = models.blog(
        title=blog.title,
        content=blog.content,
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# get all blogs data (FIXED: Removed parentheses from verify_token)
@app.get("/blogs")
def read_blogs(page: int = 1,
               limit: int = 5,
               search: str = Query(default=""),
                db: Session = Depends(get_db), user=Depends(verify_token)):
    query = db.query(models.blog)
    if search:
        query = query.filter(models.blog.title.ilike(f"%{search}%"))

    total = query.count()
    start = (page - 1) * limit
    blog = query.offset(start).limit(limit).all()
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": blog
    }

# Read one blog (CLEANED: Made path plural '/blogs/{id}' to match standard conventions)
@app.get("/blogs/{id}", response_model=schemas.blogResponse)
def get_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.blog).filter(models.blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog Not Found")

    return blog

# update Blog (FIXED: Removed parentheses, added missing 'return existing_blog')
@app.put("/blogs/{id}", response_model=schemas.blogResponse)
def update_blog(id: int, blog: schemas.blogCreate, db: Session = Depends(get_db), user=Depends(verify_token)):
    existing_blog = db.query(models.blog).filter(models.blog.id == id).first()

    if not existing_blog:
        raise HTTPException(status_code=404, detail="Blog Not Found")

    existing_blog.title = blog.title
    existing_blog.content = blog.content

    db.commit()
    db.refresh(existing_blog)
    return existing_blog  # Added return statement to satisfy response_model

# Delete Blog (FIXED: Removed parentheses from verify_token)
@app.delete("/blogs/{id}")
def delete_blog(id: int, db: Session = Depends(get_db), user=Depends(verify_token)):
    blog_query = db.query(models.blog).filter(models.blog.id == id)

    if not blog_query.first():
        raise HTTPException(status_code=404, detail="Blog Not Found")

    blog_query.delete()
    db.commit()
    return {
        "message": "Blog Deleted Successfully"
    }