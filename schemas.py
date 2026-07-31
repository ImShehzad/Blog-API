from pydantic import BaseModel

class blogCreate(BaseModel):
    title: str
    content: str
class blogResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True
