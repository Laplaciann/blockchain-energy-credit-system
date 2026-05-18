from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.db.models import TokenTransaction

from app.db.schemas import (
    TransactionCreate,
    TransactionResponse
)

router = APIRouter()


@router.post(
    "/transactions",
    response_model=TransactionResponse
)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):

    new_transaction = TokenTransaction(
        token_id=transaction.token_id,
        sender=transaction.sender,
        receiver=transaction.receiver,
        amount=transaction.amount
    )

    db.add(new_transaction)

    db.commit()

    db.refresh(new_transaction)

    return new_transaction


@router.get(
    "/transactions",
    response_model=list[TransactionResponse]
)
def get_transactions(
    db: Session = Depends(get_db)
):

    transactions = db.query(
        TokenTransaction
    ).all()

    return transactions

















































