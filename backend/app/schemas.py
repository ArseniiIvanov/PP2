from typing import Literal
from pydantic import BaseModel, Field

class Login(BaseModel):
    login: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=8, max_length=128, json_schema_extra={"format":"password"})

class Registration(Login):
    name: str = Field(min_length=1, max_length=100)

class Subscriptions(BaseModel):
    category: list[int]
    faculty: list[int]
    tag: list[int]

class Read(BaseModel):
    id: int
    confirm: bool = False

class Bookmark(BaseModel):
    id: int
    saved: bool

class Category(BaseModel):
    name: str = Field(min_length=1)

class News(BaseModel):
    title: str = Field(min_length=1)
    body: str = Field(min_length=1)
    category: int
    faculty: int
    tags: list[int]
    priority: Literal["Обычный","Важный","Критический"]

