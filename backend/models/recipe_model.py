def recipe_dict(title: str, ingredients: list, instructions: str, owner_id: str):
    return {
        "title": title,
        "ingredients": ingredients,
        "instructions": instructions,
        "owner_id": owner_id,
    }
