from fastapi import Response,HTTPException,Depends,APIRouter
from sqlalchemy.orm import session
from typing import List,Optional
from .. import schemas,models,oauth2
from ..database import get_db

router = APIRouter(
    prefix="/posts",
    tags=['posts']
)

@router.get("/",response_model=List[schemas.Post])
def get_post(db:session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
                                            # if my_post == []:
                                            #     raise HTTPException(status_code=404,detail="data not found!")
                                            # cursor.execute("""SELECT * FROM posts """)
                                            # posts = cursor.fetchall()
                                            # conn.commit()
    post = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    return post

@router.post("/",status_code=201,response_model=schemas.Post)
def create_post(post: schemas.PostCreate,db:session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):
    # post_dict = post.model_dump()
    # post_dict["id"] = randrange(0,100000)
    # my_post.append(post_dict)

    # cursor.execute("""INSERT INTO posts (title,content,published) VALUES(%s,%s,%s) RETURNING *""",(post.title,post.content,post.published))

    # new_post = cursor.fetchone()
    
    new_post = models.Post(owner_id=current_user.id,**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/{id}",response_model=schemas.Post)
def get_onepost(id:int,db:session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):
    # print(type(id))
    # post = find_post(id)
    # if not post:
    #     raise HTTPException(status_code=404,detail="The content not found here")
    # cursor.execute("""SELECT * FROM posts WHERE id = %s""",(str(id),))
    # post = cursor.fetchone()

    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post == None:
        raise HTTPException(status_code=404,detail="content doesn't exists!")
    
    return post

@router.delete("/{id}",status_code=204)
def delete_post(id:int,db:session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):
    # cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id),))    
    # post = cursor.fetchone()
    # conn.commit()

    post= db.query(models.Post).filter(models.Post.id == id).first()

    

    if post == None:
        raise HTTPException(status_code=404,detail=f"post with id: {id} does not exist!")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403,detail="not authorized to perform requested action")
    
    db.delete(post)
    db.commit()

    return Response(status_code=204)

    

@router.put("/{id}",response_model=schemas.Post)
def update_post(id:int,updated_post : schemas.PostBase,db:session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):

    # cursor.execute("""UPDATE posts SET title=%s,content=%s,published=%s WHERE id = %s RETURNING *""",(post.title,post.content,post.published,str(id)))

    # update_posts = cursor.fetchone()
    
    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()



    if post == None:
        raise HTTPException(status_code=404,detail=f"post with id: {id} does not exist!")

    if post.owner_id != current_user.id:
            raise HTTPException(status_code=403,detail="not authorized to perform requested action")

    post_query.update(updated_post.model_dump(),synchronize_session=False)
    db.commit()

    return post_query.first()