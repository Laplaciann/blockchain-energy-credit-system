from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True

class ProducerCreate(BaseModel):
    user_id: int
    energy_source: str
    location: str
    capacity_kw: int


class ProducerResponse(BaseModel):
    id: int
    user_id: int
    energy_source: str
    location: str
    capacity_kw: int
    verified: bool

    class Config:
        from_attributes = True

class EnergyGenerationCreate(BaseModel):
    producer_id: int
    energy_generated_kwh: float


class EnergyGenerationResponse(BaseModel):
    id: int
    producer_id: int
    energy_generated_kwh: float
    carbon_offset_kg: float
    verified: bool

    class Config:
        from_attributes = True

class EnergyTokenCreate(BaseModel):
    generation_id: int
    producer_id: int
    token_amount: float


class EnergyTokenResponse(BaseModel):
    id: int
    generation_id: int
    producer_id: int
    token_amount: float
    token_value_kwh: float
    status: str

    class Config:
        from_attributes = True

class TransactionCreate(BaseModel):
    token_id: int
    sender: str
    receiver: str
    amount: float


class TransactionResponse(BaseModel):
    id: int
    token_id: int
    sender: str
    receiver: str
    amount: float
    transaction_hash: str
    status: str

    class Config:
        from_attributes = True