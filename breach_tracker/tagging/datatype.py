"""Find the single most dangerous data class in a breach."""
<<<<<<< HEAD
from .weights import DATA_CLASS_WEIGHTS, split_classes
=======
from .weights import DATA_CLASS_WEIGHTS
>>>>>>> df68a00172aae6de9cc68fef04741d09287882ff


def get_primary_data_type(data_classes_str: str) -> str:
    """Return the highest-weight data class present (title-cased)."""
    if not isinstance(data_classes_str, str):
        return "Unknown"

<<<<<<< HEAD
    classes = split_classes(data_classes_str)
    by_weight = sorted(DATA_CLASS_WEIGHTS,
                       key=DATA_CLASS_WEIGHTS.get, reverse=True)
    for cls in by_weight:
        if cls in classes:
=======
    dcs = data_classes_str.lower()
    by_weight = sorted(DATA_CLASS_WEIGHTS,
                       key=DATA_CLASS_WEIGHTS.get, reverse=True)
    for cls in by_weight:
        if cls in dcs:
>>>>>>> df68a00172aae6de9cc68fef04741d09287882ff
            return cls.title()
    return "Other"
