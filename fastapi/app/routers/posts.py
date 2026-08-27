from .. import models,schemas,utils,oauth2
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from ..database import engine ,get_db
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional,List

router=APIRouter(prefix="/posts",tags=['users'])


@router.get('/',response_model=List[schemas.postout])
def get_posts(db:Session= Depends(get_db),current_user:int=Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):

   
    result = db.query(models.post,func.count(models.post.id).label("votes")).join(models.vote,models.vote.post_id==models.post.id,isouter=True).group_by(models.post.id).filter(models.post.title.contains(search)).limit(limit).offset(skip).all()
    print(result)
    return [
    {
        "Post": post,
        "votes": votes
    }
    for post, votes in result
]




   

@router.post('/', status_code=status.HTTP_201_CREATED,response_model=schemas.postrespones)
def create_post(data: schemas.createpost,db:Session= Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    print(current_user.password)
    new_post = models.post(owner_id=current_user.id,**data.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    # cursor.execute(
    #     """
    #     INSERT INTO posts (title, content, published)
    #     VALUES (%s, %s, %s)
    #     RETURNING *
    #     """,
    #     (data.title, data.content, data.published)
    # )

    # new_post = cursor.fetchone()
    # conn.commit()


      # post_dict = data.model_dump() # CONVERT PYDANTIC MODEL TO PY DICT
        # post_dict["id"] = randrange(0, 10000000)# add is to each value in the dict
        # my_posts.append(post_dict)

    return  new_post

# def create_post(data:dict = Body(...)):
#     print(data)
#     return{"new post",f"title {data['title']} content:{data['content']}"}




@router.get("/{id}",response_model=schemas.postout)
def get_post(id:int, response:Response,db:Session= Depends(get_db)):

   #post = db.query(models.post).filter(models.post.id==id).first()
   post = db.query(models.post,func.count(models.post.id).label("votes")).join(models.vote,models.vote.post_id==models.post.id,isouter=True).group_by(models.post.id).filter(models.post.id==id).first()
   
#    cursor.execute(""" SELECT * FROM posts WHERE id = %s """,(str(id)))
#    post = cursor.fetchone()
   if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=F"POST WITH ID {id} WAS NOT FOUND")
        # response.status_code=status.HTTP_404_NOT_FOUND
   print(post)
   return post 







@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session= Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):

    post_query=db.query(models.post).filter(models.post.id==id)
    post = post_query.first()


    if  post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if post.owner_id !=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}",response_model=schemas.postrespones)
def update_post(id:int,data:schemas.createpost,db:Session= Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    post_query=db.query(models.post).filter(models.post.id==id)
    post = post_query.first()
 

    if post==None:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    if post.owner_id !=current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
   
    post_query.update(data.model_dump(),synchronize_session=False)
    db.commit()
    return post.first()