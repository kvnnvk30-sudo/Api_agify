from pydantic import BaseModel
from typing import List


class Michael(BaseModel):
    name: str
    age: int
    count: int


class GenderResponse(BaseModel):
    name: str
    gender: str
    probability: float
    count: int


class CountryInfo(BaseModel):
    country_id: str
    probability: float


class NationalityResponse(BaseModel):
    name: str
    country: List[CountryInfo]