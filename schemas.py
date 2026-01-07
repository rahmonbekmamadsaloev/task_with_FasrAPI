from pydantic import BaseModel

class UserCreate (BaseModel):
    username: str
    email: str
    
    
class UserOut (BaseModel) :
    id: int
    username: str
    email: str
    
    
class TaskCreate (BaseModel):
    title: str
    description: str | None = None
    user_id: int

class TaskUpdate (BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    
    
class TaskOut (BaseModel) :
    id: int
    title: str
    description: str | None
    completed: bool
    user_id: int
    
    
    
    
    
    
    