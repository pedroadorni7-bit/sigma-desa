import json
import os

from fastapi import APIRouter, HTTPException
from shapely.geometry import shape
from shapely.geometry import shape, Point
from app.database import SessionLocal
from app.models import PontoGIS
from app.schemas import PontoGISCreate

router = APIRouter()

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

GEOJSON_PATH = os.path.join(
    BASE_DIR,
    "data",
    "uso_ocupacao_teste.geojson"
)

with open(GEOJSON_PATH, "r", encoding="utf-8") as arquivo:
    geojson_data = json.load(arquivo)

features = geojson_data["features"]


@router.get("/gis/usos-solo")
def listar_usos_solo():
    usos = []

    for feature in features:
        uso = feature["properties"]["desc_uso_solo"]

        if uso not in usos:
            usos.append(uso)

    return {
        "usos_solo": usos
    }


@router.get("/gis/area/{uso}")
def area_por_uso(uso: str):
    area_total = 0

    for feature in features:
        props = feature["properties"]

        if props["desc_uso_solo"] == uso:
            area_total += props["area_ha"]

    if area_total == 0:
        raise HTTPException(
            status_code=404,
            detail="Uso do solo não encontrado"
        )

    return {
        "uso": uso,
        "area_total_ha": area_total
    }


@router.post("/gis/ponto")
def salvar_ponto(dados: PontoGISCreate):

    ponto = Point(
        dados.longitude,
        dados.latitude
    )

    uso_solo = None

    for feature in features:

        geometria = shape(
            feature["geometry"]
        )

        if geometria.contains(ponto):
            uso_solo = feature[
                "properties"
            ]["desc_uso_solo"]
            break

    if uso_solo is None:
        raise HTTPException(
            status_code=404,
            detail="Ponto fora das áreas cadastradas"
        )

    db = SessionLocal()

    novo_ponto = PontoGIS(
        latitude=dados.latitude,
        longitude=dados.longitude,
        descricao_uso_solo=uso_solo
    )

    db.add(novo_ponto)
    db.commit()
    db.refresh(novo_ponto)

    db.close()

    return {
        "id": novo_ponto.id,
        "latitude": novo_ponto.latitude,
        "longitude": novo_ponto.longitude,
        "descricao_uso_solo": uso_solo
    }


@router.get("/gis/pontos")
def listar_pontos():
    db = SessionLocal()

    pontos = db.query(PontoGIS).all()

    resultado = []

    for ponto in pontos:
        resultado.append({
            "id": ponto.id,
            "latitude": ponto.latitude,
            "longitude": ponto.longitude,
            "descricao_uso_solo": ponto.descricao_uso_solo
        })

    db.close()

    return resultado