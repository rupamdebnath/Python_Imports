def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed: list[str] = light_spell_allowed_ingredients()
    ingredients_lower: str = ingredients.lower()

    check_string: str = ingredients_lower.replace("wind", "air")
    is_valid: bool = any(item in check_string for item in allowed)
    status_keyword: str = "VALID" if is_valid else "INVALID"

    return f"{ingredients} - {status_keyword}"
