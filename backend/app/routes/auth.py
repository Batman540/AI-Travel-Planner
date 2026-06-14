from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.models.user import User

from app.auth.hash import hash_password
from app.auth.hash import verify_password

from app.auth.jwt_handler import create_access_token


router = APIRouter()


@router.post("/signup")
def signup(
    email: str,
    password: str,
    db: Session = Depends(get_db)
):

    new_user = User(
        email=email,
        password=hash_password(password)
    )

    db.add(new_user)

    db.commit()

    return {
        "message": "User saved"
    }


@router.post("/login")
def login(
    email: str,
    password: str,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    valid_password = verify_password(
        password,
        user.password
    )

    if not valid_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={"sub": user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }