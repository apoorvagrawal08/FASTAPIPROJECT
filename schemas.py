from pydantic import BaseModel

#input schemas 
class Blogcreate(BaseModel):
    title:str
    content:str

#output schemas
class BlogResponse(BaseModel):
    id:int
    title:str
    content:str

    class config:
        from_attributes = True 
        