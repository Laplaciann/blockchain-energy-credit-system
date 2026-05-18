from faker import Faker
from random import randint, choice, uniform
from datetime import datetime, timedelta

from app.db.database import SessionLocal
from app.db.models import (
    User,
    Producer,
    EnergyGeneration,
    EnergyToken,
    TokenTransaction
)

fake = Faker()

db = SessionLocal()

energy_sources = [
    "solar",
    "wind",
    "hydro"
]

locations = [
    "Rajasthan",
    "Gujarat",
    "Tamil Nadu",
    "Karnataka",
    "Maharashtra"
]

token_statuses = [
    "minted",
    "retired"
]


# =========================
# CREATE PRODUCERS
# =========================

producers = []

for i in range(10):

    user = User(
        name=fake.company(),
        email=fake.unique.email(),
        role="producer"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    producer = Producer(
        user_id=user.id,
        energy_source=choice(energy_sources),
        location=choice(locations),
        capacity_kw=randint(1000, 10000),
        verified=True
    )

    db.add(producer)
    db.commit()
    db.refresh(producer)

    producers.append(producer)


# =========================
# CREATE GENERATION RECORDS
# =========================

generations = []

for producer in producers:

    for day in range(90):

        energy_generated = uniform(1000, 10000)

        generation = EnergyGeneration(
            producer_id=producer.id,
            energy_generated_kwh=energy_generated,
            carbon_offset_kg=energy_generated * 0.5,
            verified=True,
            generation_timestamp=(
                datetime.utcnow() -
                timedelta(days=day)
            )
        )

        db.add(generation)
        db.commit()
        db.refresh(generation)

        generations.append(generation)


# =========================
# CREATE TOKENS
# =========================

tokens = []

for generation in generations:

    token = EnergyToken(
        generation_id=generation.id,
        producer_id=generation.producer_id,
        token_amount=generation.energy_generated_kwh,
        token_value_kwh=generation.energy_generated_kwh,
        status=choice(token_statuses)
    )

    db.add(token)
    db.commit()
    db.refresh(token)

    tokens.append(token)


# =========================
# CREATE TRANSACTIONS
# =========================

for token in tokens:

    transaction = TokenTransaction(
        token_id=token.id,
        sender=fake.company(),
        receiver=fake.company(),
        amount=token.token_amount
    )

    db.add(transaction)

db.commit()

print("Database seeded successfully.")
