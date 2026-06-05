from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Produto, MovimentacaoCaixa
from app.schemas import ProdutoCreate, ProdutoUpdate

router = APIRouter()


@router.post("/produtos")
def create_produto(produto: ProdutoCreate):
    db: Session = SessionLocal()

    novo_produto = Produto(
        nome=produto.nome,
        descricao=produto.descricao,
        valor=produto.valor
    )

    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)

    db.close()

    return novo_produto


@router.get("/produtos")
def get_produtos():
    db: Session = SessionLocal()

    produtos = db.query(Produto).all()

    db.close()

    return produtos


@router.get("/produtos/{produto_id}")
def get_produto(produto_id: int):
    db: Session = SessionLocal()

    produto = db.query(Produto).filter(
        Produto.id == produto_id
    ).first()

    db.close()

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return produto


@router.put("/produtos/{produto_id}")
def update_produto(
    produto_id: int,
    produto_data: ProdutoUpdate
):
    db: Session = SessionLocal()

    produto = db.query(Produto).filter(
        Produto.id == produto_id
    ).first()

    if not produto:
        db.close()

        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    produto.nome = produto_data.nome
    produto.descricao = produto_data.descricao
    produto.valor = produto_data.valor

    db.commit()
    db.refresh(produto)

    db.close()

    return produto


@router.delete("/produtos/{produto_id}")
def delete_produto(produto_id: int):
    db: Session = SessionLocal()

    produto = db.query(Produto).filter(
        Produto.id == produto_id
    ).first()

    if not produto:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    movimentacao = db.query(MovimentacaoCaixa).filter(
        MovimentacaoCaixa.produto_id == produto_id
    ).first()

    if movimentacao:
        db.close()
        raise HTTPException(
            status_code=400,
            detail="Produto possui movimentações no caixa e não pode ser removido"
        )

    db.delete(produto)
    db.commit()

    db.close()

    return {
        "message": "Produto removido"
    }
