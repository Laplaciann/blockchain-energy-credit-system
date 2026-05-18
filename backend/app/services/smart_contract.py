from fastapi import HTTPException

from app.db.models import (
    EnergyGeneration,
    EnergyToken
)


def validate_token_mint(
    generation: EnergyGeneration,
    token_amount: float
):

    if not generation.verified:
        raise HTTPException(
            status_code=400,
            detail="Energy generation not verified"
        )

    if token_amount > generation.energy_generated_kwh:
        raise HTTPException(
            status_code=400,
            detail="Token amount exceeds generated energy"
        )


def validate_token_transfer(
    token: EnergyToken
):

    if token.status == "retired":
        raise HTTPException(
            status_code=400,
            detail="Retired tokens cannot be transferred"
        )