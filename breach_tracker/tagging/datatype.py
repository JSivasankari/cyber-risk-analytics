"""Find the single most dangerous data class in a breach."""
from .weights import DATA_CLASS_WEIGHTS, split_classes


def get_primary_data_type(data_classes_str: str) -> str:
    """Return the highest-weight data class present (title-cased)."""
    if not isinstance(data_classes_str, str):
        return "Unknown"

    classes = split_classes(data_classes_str)
    by_weight = sorted(DATA_CLASS_WEIGHTS,
                       key=DATA_CLASS_WEIGHTS.get, reverse=True)
    for cls in by_weight:
        if cls in classes:
            return cls.title()
    return "Other"
