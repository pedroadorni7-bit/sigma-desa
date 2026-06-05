from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Produto, MovimentacaoCaixa
from app.schemas import MovimentacaoCreate

router = APIRouter()


@router.post("/caixa/movimentacao")
def criar_movimentacao(dados: MovimentacaoCreate):
    db: Session = SessionLocal()

    produto = db.query(Produto).filter(
        Produto.id == dados.produto_id
    ).first()

    if not produto:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    valor_total = produto.valor * dados.quantidade

    if dados.tipo == "saida":
        valor_total = valor_total * -1

    movimentacao = MovimentacaoCaixa(
        produto_id=dados.produto_id,
        quantidade=dados.quantidade,
        tipo=dados.tipo,
        valor_total=valor_total
    )

    db.add(movimentacao)
    db.commit()
    db.refresh(movimentacao)

    db.close()

    return movimentacao


@router.get("/caixa")
def resumo_caixa():
    db: Session = SessionLocal()

    movimentacoes = db.query(MovimentacaoCaixa).all()

    total = sum(
        movimentacao.valor_total
        for movimentacao in movimentacoes
    )

    db.close()

    return {
        "total_caixa": total,
        "movimentacoes": movimentacoes
    }