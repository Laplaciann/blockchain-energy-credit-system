from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.db.models import EnergyGeneration

from app.db.schemas import (
    EnergyGenerationCreate,
    EnergyGenerationResponse
)

router = APIRouter()


@router.post(
    "/generation",
    response_model=EnergyGenerationResponse
)
def create_generation(
    generation: EnergyGenerationCreate,
    db: Session = Depends(get_db)
):

    carbon_offset = (
        generation.energy_generated_kwh * 0.5
    )

    new_generation = EnergyGeneration(
        producer_id=generation.producer_id,
        energy_generated_kwh=generation.energy_generated_kwh,
        carbon_offset_kg=carbon_offset
    )

    db.add(new_generation)

    db.commit()

    db.refresh(new_generation)

    return new_generation


@router.get(
    "/generation",
    response_model=list[EnergyGenerationResponse]
)
def get_generation_records(
    db: Session = Depends(get_db)
):

    records = db.query(EnergyGeneration).all()

    return records