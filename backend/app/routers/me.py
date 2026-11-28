from fastapi import APIRouter, Depends
from sqlalchemy import delete, func
from sqlalchemy.dialects.sqlite import insert
from .. import models
from ..auth import current_user
from ..database import database
from ..schemas import Read, Bookmark, Subscriptions
from ..services import feed, TOPICS

router=APIRouter(tags=["Лента и личный кабинет"])

@router.get("/feed")
def get_feed(user=Depends(current_user), db=Depends(database)):
    return feed(db,user)

@router.post("/read")
def read(body: Read,user=Depends(current_user),db=Depends(database)):
    stmt = insert(models.Receipt).values(person=user.id, news=body.id, confirmed=int(body.confirm))
    db.execute(stmt.on_conflict_do_update(index_elements=["person","news"],
               set_={"confirmed":func.max(models.Receipt.confirmed,stmt.excluded.confirmed)}))
    return {"ok":True}

@router.post("/bookmark")
def bookmark(body: Bookmark,user=Depends(current_user),db=Depends(database)):
    if body.saved:
        db.execute(insert(models.Bookmark).values(person=user.id,news=body.id).on_conflict_do_nothing())
    else:
        db.execute(delete(models.Bookmark).where(models.Bookmark.person==user.id,models.Bookmark.news==body.id))
    return {"ok":True}

@router.post("/subscriptions")
def subscriptions(body: Subscriptions,user=Depends(current_user),db=Depends(database)):
    for key, (_, subscription) in TOPICS.items():
        db.execute(delete(subscription).where(subscription.person==user.id))
        db.add_all(subscription(person=user.id,**{key:value}) for value in set(getattr(body,key)))
    db.flush()
    return {"ok":True}
