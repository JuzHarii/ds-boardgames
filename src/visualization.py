"""Shared visualization styling and annotation helpers."""

import matplotlib.pyplot as plt
import seaborn as sns


def configure_plot_style() -> None:
    """Apply consistent typography, gridlines, and color palette across notebooks."""
    style_name = "seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default"
    plt.style.use(style_name)
    sns.set_palette("colorblind")
    plt.rcParams.update(
        {
            "figure.dpi": 110,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.labelsize": 10,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 9,
            "figure.titlesize": 14,
            "figure.titleweight": "bold",
        }
    )


def annotate_bars(
    ax: plt.Axes,
    fmt: str = "{:,.0f}",
    horizontal: bool = True,
    pad_ratio: float = 0.015,
) -> None:
    """Attach value labels next to bar patches on horizontal or vertical bar charts."""
    if horizontal:
        x_max = ax.get_xlim()[1]
        for patch in ax.patches:
            val = patch.get_width()
            if val <= 0:
                continue
            ax.text(
                val + x_max * pad_ratio,
                patch.get_y() + patch.get_height() / 2,
                fmt.format(val),
                va="center",
                ha="left",
                fontsize=8.5,
            )
    else:
        y_max = ax.get_ylim()[1]
        for patch in ax.patches:
            val = patch.get_height()
            if val <= 0:
                continue
            ax.text(
                patch.get_x() + patch.get_width() / 2,
                val + y_max * pad_ratio,
                fmt.format(val),
                va="bottom",
                ha="center",
                fontsize=8.5,
            )

