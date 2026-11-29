from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func
from .. import models
from ..auth import editor
from ..database import database
from ..schemas import News, Category

router=APIRouter(tags=["Редакция"],dependencies=[Depends(editor)])

@router.post("/category")
def category(body: Category,db=Depends(database)):
    if not body.name.strip():
        raise HTTPException(422,"Введите название категории")
    db.add(models.Category(name=body.name.strip()))
    db.flush()
    return {"ok":True}

@router.post("/news",status_code=201)
def publish(body: News,user=Depends(editor),db=Depends(database)):
    if not body.title.strip() or not body.body.strip():
        raise HTTPException(422,"Введите заголовок и текст")
    news=models.News(title=body.title.strip(),body=body.body.strip(),category=body.category,
                     faculty=body.faculty,author=user.id,priority=body.priority)
    db.add(news)
    db.flush()
    db.add_all(models.NewsTag(news=news.id,tag=t) for t in set(body.tags))
    db.flush()
    return {"id":news.id}

@router.get("/analytics")
def analytics(db=Depends(database)):
    query = select(models.News.title, func.count(models.Receipt.news).label("reads"),
                   func.coalesce(func.sum(models.Receipt.confirmed),0).label("confirmations")
                   ).outerjoin(models.Receipt).group_by(models.News.id).order_by(models.News.id.desc())
    return db.execute(query).mappings().all()
