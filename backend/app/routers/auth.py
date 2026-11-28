import re
import secrets
from sqlalchemy import select, delete
from sqlalchemy.exc import IntegrityError
from ..models import Account, Person, LoginSession
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from ..auth import digest, verifier, issue_session
from ..database import database
from ..schemas import Login, Registration

router = APIRouter(tags=["Аккаунт"])

@router.post("/register")
def register(body: Registration, request: Request, response: Response, db=Depends(database)):
    login = body.login.strip().lower()
    name = body.name.strip()
    if not name or not re.fullmatch(r"[a-z0-9._@+-]{3,100}", login):
        raise HTTPException(422,"Проверьте имя и логин")
    salt = secrets.token_hex(16)
    password_hash = verifier(body.password,salt)
    person = Person(name=name, role="student", faculty=1)
    db.add(person)
    db.flush()
    try:
        db.add(Account(person=person.id,login=login,salt=salt,verifier=password_hash))
        db.flush()
    except IntegrityError:
        raise HTTPException(409,"Логин уже занят")
    return issue_session(request,response,db,person.id)

@router.post("/login")
def login(body: Login, request: Request, response: Response, db=Depends(database)):
    acc = db.scalar(select(Account).where(Account.login == body.login.strip().lower()))
    candidate = verifier(body.password, acc.salt if acc else "0"*32)
    if not acc or not secrets.compare_digest(candidate,acc.verifier):
        raise HTTPException(401,"Неверный логин или пароль")
    return issue_session(request,response,db,acc.person)

@router.post("/logout")
def logout(request: Request, response: Response, db=Depends(database)):
    db.execute(delete(LoginSession).where(LoginSession.digest == digest(request.cookies.get("session",""))))
    response.delete_cookie("session")
    return {"ok":True}
