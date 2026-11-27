from sqlalchemy import select
from .models import LoginSession, Person
import hashlib
import secrets
import time
from fastapi import Depends, HTTPException, Request
from .database import database

def verifier(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100000).hex()

def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()

def issue_session(request, response, db, person):
    token = secrets.token_hex(32)
    lifetime = 7 * 86400
    db.add(LoginSession(digest=digest(token), person=person, expires=int((time.time()+lifetime)*1000)))
    db.flush()
    response.set_cookie("session", token, max_age=lifetime, httponly=True, secure=request.url.scheme=="https", samesite="strict")
    return {"ok": True}

def current_user(request: Request, db=Depends(database)):
    row = db.scalar(select(Person).join(LoginSession, LoginSession.person == Person.id).where(
        LoginSession.digest == digest(request.cookies.get("session","")),
        LoginSession.expires > time.time()*1000))
    if row is None:
        raise HTTPException(401,"Войдите в аккаунт")
    return row

def editor(user=Depends(current_user)):
    if user.role != "editor":
        raise HTTPException(403,"Требуются права редактора")
    return user
