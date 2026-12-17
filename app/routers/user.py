from fastapi import Response,HTTPException,Depends,APIRouter
from sqlalchemy.orm import session
from typing import List
from .. import schemas,utils,models
from ..database import get_db

router = APIRouter(
      prefix="/users",
      tags=['users']
)

@router.get("/",response_model=List[schemas.UserOut])
def get_users(db:session = Depends(get_db)):
    users = db.query(models.User).all()

    if users == None:
                raise HTTPException(status_code=404,detail="content doesn't exists!")
    return users


@router.get("/{id}",response_model=schemas.UserOut)
def get_user(id:int,db:session=Depends(get_db)):
    user_query = db.query(models.User).filter(models.User.id == id)
    user = user_query.first()

    if user == None:
            raise HTTPException(status_code=404,detail="content doesn't exists!")
    return user

@router.post("/",status_code=201,response_model=schemas.UserOut)
def create_user(user: schemas.Usercreate,db:session = Depends(get_db)):

    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.delete("/{id}",status_code=204)
def delete_user(id : int,db:session = Depends(get_db)):

    user = db.query(models.User).filter(models.User.id == id).first()

    if user == None:
          raise HTTPException(status_code=404,detail=f"id: {id} doesn't exits!")

    db.delete(user)
    db.commit()

    return Response(status_code=204)


@router.put("/{id}",response_model=schemas.UserOut)
def update_user(id:int,user:schemas.Usercreate,db:session = Depends(get_db)):

    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    user_query = db.query(models.User).filter(models.User.id == id)
    user_data = user_query.first()



    if user_data ==None:
          raise HTTPException(status_code=404,detail=f"id: {id} doesn't exits!")

    user_query.update(user.model_dump(),synchronize_session=False)
    db.commit()

    return user_query.first()