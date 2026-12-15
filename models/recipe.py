from pydantic import BaseModel


class Recipe(BaseModel):
    title: str
    description: str
    time: str
    difficulty: str
    ingredients: list[str]
    steps: list[str]
    tip: str
    kilocalories: str
    carbohydrates: str
    fats: str
    proteins: str
