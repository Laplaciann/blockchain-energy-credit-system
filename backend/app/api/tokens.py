from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.db.models import EnergyToken

from app.db.schemas import (
    EnergyTokenCreate,
    EnergyTokenResponse
)

from fastapi import HTTPException

from app.db.models import (
    EnergyToken,
    EnergyGeneration
)

from app.services.smart_contract import (
    validate_token_mint
)

router = APIRouter()


@router.post(
    "/tokens/mint",
    response_model=EnergyTokenResponse
)
def mint_tokens(
    token: EnergyTokenCreate,
    db: Session = Depends(get_db)
):

    generation = db.query(
        EnergyGeneration
    ).filter(
        EnergyGeneration.id == token.generation_id
    ).first()

    if not generation:
        raise HTTPException(
            status_code=404,
            detail="Generation record not found"
        )

    validate_token_mint(
        generation,
        token.token_amount
    )

    new_token = EnergyToken(
        generation_id=token.generation_id,
        producer_id=token.producer_id,
        token_amount=token.token_amount,
        token_value_kwh=token.token_amount
    )

    db.add(new_token)

    db.commit()

    db.refresh(new_token)

    return new_token


@router.get(
    "/tokens",
    response_model=list[EnergyTokenResponse]
)
def get_tokens(
    db: Session = Depends(get_db)
):

    tokens = db.query(EnergyToken).all()

    return tokens

@router.put("/tokens/{token_id}/retire")
def retire_token(
    token_id: int,
    db: Session = Depends(get_db)
):

    token = db.query(
        EnergyToken
    ).filter(
        EnergyToken.id == token_id
    ).first()

    if not token:
        raise HTTPException(
            status_code=404,
            detail="Token not found"
        )

    token.status = "retired"

    db.commit()

    return {
        "message": "Token retired successfully"
    }