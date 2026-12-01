"""Reusable preprocessing and EDA profiling helpers for BGG data."""

from collections import Counter
import numpy as np
import pandas as pd

# BGG catch-all/meta database entries (not actual playable board games)
META_ENTRY_IDS = (18291, 21804, 23953, 5985, 22427, 18785)

# Numeric fields where 0 represents "unspecified/unvoted" rather than a real measurement
ZERO_PLACEHOLDER_COLS = (
    "Year Published",
    "Min Players",
    "Max Players",
    "Play Time",
    "Min Age",
    "Complexity Average",
)

INT_TARGET_COLS = (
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


def clean_bgg_baseline(df: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Apply non-destructive baseline cleaning without train/test leakage.

    Steps:
    1. Strip leading/trailing whitespace (including non-breaking spaces) in text columns.
    2. Remove verified BGG catch-all meta-entries (prototypes, accessories, books/magazines).
    3. Convert disguised zero placeholders into missing values (pd.NA / np.nan),
       preserving negative historical BCE years in Year Published.
    4. Group missing Domains under 'Uncategorized' (MNAR pattern).
    5. Cast integer identifier/count columns to pandas nullable Int64.
    """
    cleaned = df.copy()
    n_start = len(cleaned)

    for col in ("Name", "Mechanics", "Domains"):
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    meta_mask = cleaned["ID"].isin(META_ENTRY_IDS)
    n_meta = int(meta_mask.sum())
    cleaned = cleaned.loc[~meta_mask].copy()
    if verbose:
        print(
            f"[Bước 1 - Loại bỏ mục meta] {n_start:,} -> {len(cleaned):,} dòng "
            f"(loại bỏ {n_meta} mục catch-all không phải board game cụ thể)."
        )

    for col in ZERO_PLACEHOLDER_COLS:
        if col not in cleaned.columns:
            continue
        zero_mask = cleaned[col] == 0
        n_zeros = int(zero_mask.sum())
        cleaned.loc[zero_mask, col] = np.nan
        if verbose:
            print(f"[Bước 2 - Chuẩn hóa placeholder] '{col}': chuyển {n_zeros:,} giá trị 0 -> NaN (giữ nguyên {len(cleaned):,} dòng).")

    if "Domains" in cleaned.columns:
        n_dom_na = int(cleaned["Domains"].isna().sum())
        cleaned["Domains"] = cleaned["Domains"].fillna("Uncategorized")
        if verbose:
            print(f"[Bước 3 - Xử lý Domains thiếu] Gán {n_dom_na:,} dòng NaN -> 'Uncategorized' (giữ nguyên {len(cleaned):,} dòng).")

    for col in INT_TARGET_COLS:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].round().astype("Int64")

    if verbose:
        print(f"[Hoàn tất] Kích thước tập dữ liệu sạch nền tảng: {cleaned.shape[0]:,} dòng x {cleaned.shape[1]} cột.")

    return cleaned


def summarize_numerical(df: pd.DataFrame, cols: list[str] | None = None) -> pd.DataFrame:
    """Compute distribution, spread, and outlier metrics (IQR & Z-score) for numerical columns."""
    if cols is None:
        cols = df.select_dtypes(include=[np.number]).columns.tolist()

    rows = []
    for col in cols:
        series = df[col].dropna().astype(float)
        if series.empty:
            continue
        q1 = series.quantile(0.25)
        med = series.median()
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        iqr_mask = (series < q1 - 1.5 * iqr) | (series > q3 + 1.5 * iqr)
        std_val = series.std()
        z_outliers = int((np.abs((series - series.mean()) / std_val) > 3).sum()) if std_val > 0 else 0
        rows.append(
            {
                "Column": col,
                "Count": len(series),
                "Mean": series.mean(),
                "Std": std_val,
                "Min": series.min(),
                "Q1": q1,
                "Median": med,
                "Q3": q3,
                "Max": series.max(),
                "IQR": iqr,
                "Skewness": series.skew(),
                "Kurtosis": series.kurt(),
                "IQR_Outliers": int(iqr_mask.sum()),
                "IQR_Outliers_%": float(iqr_mask.mean() * 100),
                "Z3_Outliers": z_outliers,
            }
        )
    return pd.DataFrame(rows)


def summarize_missing_and_zeros(df: pd.DataFrame, zero_cols: tuple[str, ...] = ZERO_PLACEHOLDER_COLS) -> pd.DataFrame:
    """Summarize both explicit NaN counts and disguised zero-value counts per column."""
    total = len(df)
    records = []
    for col in df.columns:
        nan_count = int(df[col].isna().sum())
        zero_count = int((df[col] == 0).sum()) if col in zero_cols else 0
        if nan_count == 0 and zero_count == 0:
            continue
        effective_missing = nan_count + zero_count
        records.append(
            {
                "Column": col,
                "Explicit_NaN": nan_count,
                "Explicit_NaN_%": nan_count / total * 100,
                "Zero_Placeholder": zero_count,
                "Zero_Placeholder_%": zero_count / total * 100,
                "Effective_Missing": effective_missing,
                "Effective_Missing_%": effective_missing / total * 100,
            }
        )
    return pd.DataFrame(records).sort_values("Effective_Missing_%", ascending=False).reset_index(drop=True)


def count_multilabel_tokens(series: pd.Series, fill_missing: str | None = None) -> pd.Series:
    """Split comma-separated multi-label strings and return descending token frequency counts."""
    target = series.fillna(fill_missing) if fill_missing is not None else series.dropna()
    counter: Counter[str] = Counter()
    for val in target:
        tokens = [token.strip() for token in str(val).split(",") if token.strip()]
        counter.update(tokens)
    return pd.Series(counter).sort_values(ascending=False)
