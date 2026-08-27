from .. import models,schemas,utils
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from ..database import engine ,get_db
from sqlalchemy.orm import Session

router=APIRouter(prefix='/users',tags=['users'])

@router.post('/', status_code=status.HTTP_201_CREATED,response_model=schemas.userresponses)
def create_user(user:schemas.createuser,db:Session= Depends(get_db)):

    hashed_password = utils.hash(user.password)
    user.password=hashed_password

    new_user = models.user(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get('/{id}',response_model=schemas.userresponses)
def get_user(id:int,db:Session= Depends(get_db)):
    user=db.query(models.user).filter(models.user.id==id).first()

    if not user :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id {id} not found")
    return user
