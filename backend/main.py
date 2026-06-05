from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine
from app.models import Base
from app.routers.users import router as users_router
from app.routers.produtos import router as produtos_router
from app.routers.caixa import router as caixa_router
from app.routers.gis import router as gis_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router)
app.include_router(produtos_router)
app.include_router(caixa_router)
app.include_router(gis_router)


@app.get("/")
def home():
    return {"message": "API funcionando"}
