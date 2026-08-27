
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field
class postbase (BaseModel):
    title: str
    content: str
    
    published:bool = True


class createpost (postbase):

    pass


class createuser(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8, max_length=72)



class userresponses(BaseModel):
    id:int
    email:EmailStr
    
    class config:
            orm_mode=True

class postrespones(BaseModel):
    title: str
    content: str
    published:bool = True
    owner:userresponses

    owner_id:int
    class config:
        orm_mode=True

class postout(BaseModel):
    Post: postrespones
    votes: int

    model_config = ConfigDict(from_attributes=True)
class userlogin(BaseModel):
     email : EmailStr
     password : str = Field(min_length=8, max_length=72)                 




class token(BaseModel):
     access_token : str
     token_type : str



class token_data(BaseModel):
     id:Optional[int]=None



class vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge=-1, le=1)]