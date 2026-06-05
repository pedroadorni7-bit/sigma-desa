from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User
from app.schemas import UserCreate, UserUpdate, LoginData
from app.security import hash_password, verify_password
from app.auth import create_access_token
from fastapi import Header
from app.auth import verify_token

router = APIRouter()


@router.post("/users")
def create_user(user: UserCreate):
    db: Session = SessionLocal()

    email_existente = db.query(User).filter(
        User.email == user.email
    ).first()

    if email_existente:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
        )

    novo_usuario = User(
        nome=user.nome,
        email=user.email,
        senha=hash_password(user.senha)
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    db.close()

    return {
        "id": novo_usuario.id,
        "nome": novo_usuario.nome,
        "email": novo_usuario.email
    }


@router.get("/users")
def get_users():
    db: Session = SessionLocal()

    usuarios = db.query(User).all()

    resultado = []

    for usuario in usuarios:
        resultado.append({
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email
        })

    db.close()

    return resultado


@router.get("/users/{user_id}")
def get_user(user_id: int):
    db: Session = SessionLocal()

    usuario = db.query(User).filter(User.id == user_id).first()

    db.close()

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado"
        )

    return {
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email
    }


@router.delete("/users/{user_id}")
def delete_user(user_id: int):
    db: Session = SessionLocal()

    usuario = db.query(User).filter(User.id == user_id).first()

    if not usuario:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado"
        )

    db.delete(usuario)
    db.commit()

    db.close()

    return {"message": "Usuário removido"}


@router.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserUpdate):
    db: Session = SessionLocal()

    usuario = db.query(User).filter(User.id == user_id).first()

    if not usuario:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado"
        )

    email_existente = db.query(User).filter(
        User.email == user_data.email,
        User.id != user_id
    ).first()

    if email_existente:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
        )

    usuario.nome = user_data.nome
    usuario.email = user_data.email

    db.commit()
    db.refresh(usuario)

    db.close()

    return usuario


@router.post("/login")
def login(data: LoginData):
    db: Session = SessionLocal()

    usuario = db.query(User).filter(
        User.email == data.email
    ).first()

    db.close()

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Email ou senha inválidos"
        )

    if not verify_password(
        data.senha,
        usuario.senha
    ):
        raise HTTPException(
            status_code=401,
            detail="Email ou senha inválidos"
        )

    token = create_access_token(
        {"sub": usuario.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/me")
def get_me(token: str):
    email = verify_token(token)

    return {
        "email": email,
        "message": "Token válido"
    }
