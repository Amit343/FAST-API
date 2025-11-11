from pydantic import BaseModel, EmailStr,ConfigDict
from typing import Optional

'''
schemas : It is only required for data validation you can do without schemas 
but it is good-practice for  production .
'''

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    hashed_password: str

class UserResponse(UserCreate):
    id: int
    is_active: bool
    hashed_password: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

   