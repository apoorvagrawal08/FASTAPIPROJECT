from fastapi import FastAPI, Depends,HTTPException,Query
from sqlalchemy.orm import Session
from database import engine ,SessionLocal
from auth import create_token ,verify_token
import models,schemas
models.Base.metadata.create_all(bind = engine)

app = FastAPI()
#db dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#login api 
@app.post("/login")
def login():
    return{
        "access_token": create_token({"user":"admin"}),
        "token_type": "bearer"
    }
#home
@app.get("/")
def home():
    return{
        "message":'Blog api started '
    }
#create blog
@app.post("/blog",response_model=schemas.BlogResponse)
def create_blog(blog:schemas.Blogcreate,db:Session =Depends(get_db),user = Depends(verify_token)):
    new_blog = models.Blog(
        title = blog.title,
        content = blog.content
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    return new_blog 


#read all blogs
@app.get("/blogs")
def get_blogs(
    page: int = 1,
    limit: int = 5,
    search: str = Query(default=""),
    db: Session = Depends(get_db)
):
    query = db.query(models.Blog)

    # Search logic
    if search:
        query = query.filter(
            models.Blog.title.ilike(f"%{search}%")
        )

    # Pagination logic
    total = query.count()
    start = (page - 1) * limit

    blogs = query.offset(start).limit(limit).all()

    # IMPORTANT: Return the data
    return {
        "total": total,
        "page": page,
        "limit": limit,
        "blogs": blogs
    }
@app.get("/blogs/{id}",response_model=schemas.BlogResponse)
def get_blog(id:int,db:Session = Depends(get_db)):
    blog = db.query(models.blog).filter(models.blog.id ==id).first()

    if not blog:
         raise HTTPException(status_code=404, detail = "blog not found ")
    return blog


#update blog api(protected )
@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def Update_blogs(id:int,blog:schemas.Blogcreate,db:Session = Depends(get_db),user = Depends(verify_token)):
    existing_blog = db.query(models.Blog).filter(models.Blog.id ==id).first()
    if not existing_blog:
             raise HTTPException(status_code=404, detail = "blog not found ")
    existing_blog.title = blog.title
    existing_blog.content = blog.content

    db.commit()

    return existing_blog

      
  
#delete   blog(protected )
@app.delete("/blog/{id}")
def delete_blog(id:int,db:Session = Depends(get_db), user = Depends(verify_token)):
     blog = db.query(models.Blog).filter(models.Blog.id ==id)
     if not blog.first():
       raise HTTPException(status_code=44, detail="Blog not found")

     blog.delete()
     db.commit()

     return {
         "message":"blog deleted succesfully"
     }
