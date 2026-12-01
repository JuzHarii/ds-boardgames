"""Source package for reusable Python modules across notebooks."""

from .data_loader import get_project_root, load_cleaned_bgg, load_raw_bgg
from .preprocessing import (
    clean_bgg_baseline,
    count_multilabel_tokens,
    summarize_missing_and_zeros,
    summarize_numerical,
)
from .visualization import annotate_bars, configure_plot_style

__all__ = [
    "get_project_root",
    "load_raw_bgg",
    "load_cleaned_bgg",
    "clean_bgg_baseline",
    "summarize_numerical",
    "summarize_missing_and_zeros",
    "count_multilabel_tokens",
    "configure_plot_style",
    "annotate_bars",
]
