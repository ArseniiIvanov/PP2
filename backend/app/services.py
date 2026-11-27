from sqlalchemy import case, select
from sqlalchemy.orm import selectinload
from .models import Bookmark, Category, Faculty, News, Receipt, SubCategory, SubFaculty, SubTag, Tag

TOPICS = {"category": (Category, SubCategory), "faculty": (Faculty, SubFaculty), "tag": (Tag, SubTag)}

def feed(db, user):
    catalog, subs = {}, {}
    for key, (topic, subscription) in TOPICS.items():
        catalog[key] = [dict(id=row.id, name=row.name) for row in db.scalars(select(topic).order_by(topic.id))]
        subs[key] = db.scalars(select(getattr(subscription,key)).where(subscription.person == user.id)).all()
    receipts = dict(db.execute(select(Receipt.news, Receipt.confirmed).where(Receipt.person == user.id)).all())
    bookmarks = set(db.scalars(select(Bookmark.news).where(Bookmark.person == user.id)))
    priority = case({"Критический": 0, "Важный": 1}, value=News.priority, else_=2)
    query = select(News).options(selectinload(News.tags)).order_by(priority, News.id.desc())
    news = []
    for row in db.scalars(query):
        item = {column.name: getattr(row,column.name) for column in News.__table__.columns}
        item.update(tags=[tag.id for tag in row.tags], confirmed=receipts.get(row.id),
                    saved=row.id if row.id in bookmarks else None)
        news.append(item)
    return dict(name=user.name, editor=user.role=="editor", catalog=catalog, subs=subs, news=news)
