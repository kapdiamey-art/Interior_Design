"""Shared color family definitions and color-matching helper."""
from typing import List

COLOR_FAMILIES = {
    "Pink": ["Pink", "Rose", "Blush", "Peach", "Red", "Maroon", "Blush Pink", "Rosewood"],
    "White": ["White", "Off White", "Off-white", "Cream", "Beige", "Ivory White"],
    "Grey": ["Grey", "Gray", "Charcoal", "Black", "Charcoal Black", "Matte Black", "Midnight Black"],
    "Brown": ["Brown", "Walnut", "Oak", "Dark Brown", "Natural Walnut", "Warm Honey", "Teak Finish", "Honey Oak", "Light Oak"],
}

NEUTRALS = [
    "white", "off white", "off-white", "cream", "beige", "grey", "gray",
    "charcoal", "black", "ivory white", "charcoal black", "matte black", "midnight black",
]


def get_color_match_priority(prod_colors: List[str], user_colors: List[str]) -> int:
    """Return match priority (1=exact, 2=family, 3=neutral, 4=no match)."""
    if not prod_colors or not user_colors:
        return 4
    prod_colors_lower = [c.lower().strip() for c in prod_colors]
    user_colors_lower = [c.lower().strip() for c in user_colors]

    for uc in user_colors_lower:
        if uc in prod_colors_lower:
            return 1

    for uc in user_colors_lower:
        family = []
        for fam, members in COLOR_FAMILIES.items():
            if uc == fam.lower() or any(uc == m.lower() for m in members):
                family = [fam.lower()] + [m.lower() for m in members]
                break
        for pc in prod_colors_lower:
            if pc in family:
                return 2

    for pc in prod_colors_lower:
        if pc in NEUTRALS:
            return 3

    return 4
