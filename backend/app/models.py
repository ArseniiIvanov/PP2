from sqlalchemy import ForeignKey, Integer, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Faculty(Base):
    __tablename__ = "faculty"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(Text, unique=True)


class Person(Base):
    __tablename__ = "person"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(Text)
    role: Mapped[str | None] = mapped_column(Text)
    faculty: Mapped[int | None] = mapped_column(Integer, ForeignKey("faculty.id"))


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(Text, unique=True)


class Tag(Base):
    __tablename__ = "tag"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(Text, unique=True)


class News(Base):
    __tablename__ = "news"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str | None] = mapped_column(Text)
    body: Mapped[str | None] = mapped_column(Text)
    category: Mapped[int | None] = mapped_column(Integer, ForeignKey("category.id"))
    faculty: Mapped[int | None] = mapped_column(Integer, ForeignKey("faculty.id"))
    author: Mapped[int | None] = mapped_column(Integer, ForeignKey("person.id"))
    priority: Mapped[str | None] = mapped_column(Text)
    date: Mapped[str | None] = mapped_column(Text, server_default=func.current_date())
    tags: Mapped[list["Tag"]] = relationship(secondary="news_tag", viewonly=True)


class NewsTag(Base):
    __tablename__ = "news_tag"

    news: Mapped[int] = mapped_column(Integer, ForeignKey("news.id"), primary_key=True)
    tag: Mapped[int] = mapped_column(Integer, ForeignKey("tag.id"), primary_key=True)


class Receipt(Base):
    __tablename__ = "receipt"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    news: Mapped[int] = mapped_column(Integer, ForeignKey("news.id"), primary_key=True)
    confirmed: Mapped[int | None] = mapped_column(Integer, server_default="0")


class Bookmark(Base):
    __tablename__ = "bookmark"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    news: Mapped[int] = mapped_column(Integer, ForeignKey("news.id"), primary_key=True)


class SubCategory(Base):
    __tablename__ = "sub_category"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    category: Mapped[int] = mapped_column(Integer, ForeignKey("category.id"), primary_key=True)


class SubTag(Base):
    __tablename__ = "sub_tag"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    tag: Mapped[int] = mapped_column(Integer, ForeignKey("tag.id"), primary_key=True)


class SubFaculty(Base):
    __tablename__ = "sub_faculty"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    faculty: Mapped[int] = mapped_column(Integer, ForeignKey("faculty.id"), primary_key=True)


class Account(Base):
    __tablename__ = "account"

    person: Mapped[int] = mapped_column(Integer, ForeignKey("person.id"), primary_key=True)
    login: Mapped[str] = mapped_column(Text, unique=True)
    salt: Mapped[str] = mapped_column(Text)
    verifier: Mapped[str] = mapped_column(Text)


class LoginSession(Base):
    __tablename__ = "login_session"

    digest: Mapped[str] = mapped_column(Text, primary_key=True)
    person: Mapped[int] = mapped_column(Integer, ForeignKey("account.person"))
    expires: Mapped[int] = mapped_column(Integer)
