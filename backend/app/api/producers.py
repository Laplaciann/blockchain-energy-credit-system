from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.db.models import Producer
from app.db.schemas import (
    ProducerCreate,
    ProducerResponse
)

router = APIRouter()


@router.post(
    "/producers",
    response_model=ProducerResponse
)
def create_producer(
    producer: ProducerCreate,
    db: Session = Depends(get_db)
):

    new_producer = Producer(
        user_id=producer.user_id,
        energy_source=producer.energy_source,
        location=producer.location,
        capacity_kw=producer.capacity_kw
    )

    db.add(new_producer)

    db.commit()

    db.refresh(new_producer)

    return new_producer


@router.get(
    "/producers",
    response_model=list[ProducerResponse]
)
def get_producers(
    db: Session = Depends(get_db)
):

    producers = db.query(Producer).all()

    return producers

























