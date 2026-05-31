from pydantic import BaseModel, constr
from typing import List

class RecipeCreate(BaseModel):
    title: constr(min_length=1)
    ingredients: List[constr(min_length=1)]
    instructions: constr(min_length=1)

class RecipeResponse(BaseModel):
    id: str
    title: str
    ingredients: List[str]
    instructions: str
    owner_id: str
    image_url: str = None
