from pydantic import BaseModel


class UserCreate(BaseModel):
    nome: str
    email: str
    senha: str


class UserUpdate(BaseModel):
    nome: str
    email: str


class LoginData(BaseModel):
    email: str
    senha: str    


class ProdutoCreate(BaseModel):
    nome: str
    descricao: str
    valor: float


class ProdutoUpdate(BaseModel):
    nome: str
    descricao: str
    valor: float    


class MovimentacaoCreate(BaseModel):
    produto_id: int
    quantidade: int
    tipo: str    


class PontoGISCreate(BaseModel):
    latitude: float
    longitude: float