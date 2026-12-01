"""Data loading utilities for the BoardGameGeek (BGG) project."""

from pathlib import Path
import pandas as pd

NULLABLE_INT_COLS = (
    "ID",
    "Year Published",
    "Min Players",
    "Max Players",
    "Play Time",
    "Min Age",
    "Users Rated",
    "BGG Rank",
    "Owned Users",
)


def get_project_root() -> Path:
    """Return the root directory of the ds-boardgames repository."""
    return Path(__file__).resolve().parent.parent


def load_raw_bgg(filepath: str | Path | None = None) -> pd.DataFrame:
    """Load raw BGG CSV using semicolon separator and comma decimal format."""
    path = Path(filepath) if filepath is not None else get_project_root() / "data" / "raw" / "bgg_dataset.csv"
    return pd.read_csv(path, sep=";", decimal=",")


def load_cleaned_bgg(filepath: str | Path | None = None) -> pd.DataFrame:
    """Load baseline-cleaned BGG CSV with nullable integer dtypes preserved."""
    path = Path(filepath) if filepath is not None else get_project_root() / "data" / "processed" / "bgg_cleaned.csv"
    dtype_map = {col: "Int64" for col in NULLABLE_INT_COLS}
    return pd.read_csv(path, dtype=dtype_map)

