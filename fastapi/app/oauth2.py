from jose import JWTError, jwt
from datetime import datetime,timedelta,timezone
from .import schemas ,database , models
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .database import engine ,get_db
from .config import settings

oauth2_schema = OAuth2PasswordBearer(tokenUrl='login')


secret_key = settings.secret_key
algorithem = settings.algorithm
access_token_expire_minutes = settings.access_token_expire_minutes

def create_token(data:dict):
  
  to_encode=data.copy()

  expire = datetime.now(timezone.utc)+timedelta(minutes=access_token_expire_minutes)
  to_encode.update({"exp":expire})

  encoded_jwt=jwt.encode(to_encode,secret_key,algorithm=algorithem)

  return encoded_jwt


def verify_token(token:str,credentials_excption):
  try:
        payload = jwt.decode(token,secret_key,algorithms=algorithem)

        id =  payload.get("user_id")

        if id is None:
            return credentials_excption
        token_data=schemas.token_data(id=id)
  except JWTError:
       raise credentials_excption
  return token_data


def get_current_user(token:str =Depends(oauth2_schema),db:Session= Depends(get_db)):

    credentials_exception= HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=f"could not validate credentials",
        headers={"WWW-Authenticate":"bearer"}
        )

    token = verify_token(token,credentials_exception)
    user = db.query(models.user).filter(models.user.id==token.id).first()

    
    return user
    
  

  



