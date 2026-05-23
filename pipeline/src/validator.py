from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class ERPRecord(BaseModel):
    transaction_id: str
    date: str
    vendor_name: str
    material_cost: float
    labor_hours: float
    status: str

    @field_validator('material_cost')
    def cost_must_be_positive(cls, value):
        if value < 0:
            raise ValueError("Material cost cannot be negative")
        return value

    @field_validator('date')
    def date_format_must_be_correct(cls, value):
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            raise ValueError(f"Incorrect date format, should be YYYY-MM-DD: {value}")