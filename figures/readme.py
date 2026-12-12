"""Charts shared by the DC bikeshare notebook and project summaries."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

FIGURES = Path(__file__).resolve().parent
NAVY = "#17395B"
TEAL = "#00796E"
ORANGE = "#BE4F24"
RIDERS = {"registered": "Zarejestrowani", "casual": "Okazjonalni"}
COLORS = {"registered": TEAL, "casual": ORANGE}
DAY_TYPES = ["Dzień roboczy", "Weekend"]


def weekly_heatmap(rentals, *, polish=False):
    means = rentals.groupby([rentals["dteday"].dt.dayofweek, "hr"])["cnt"].mean().unstack()
    assert means.shape == (7, 24) and means.notna().all().all()
    palette = LinearSegmentedColormap.from_list(
        "rentals", ["#EDF4F7", "#B6E4DC", "#5FC4B0", "#148B82", "#115A69", "#102F4A"]
    )
    fig, ax = plt.subplots(figsize=(12, 4.1))
    fig.subplots_adjust(left=0.07, right=0.985, top=0.81, bottom=0.13)
    grid = ax.pcolormesh(means, cmap=palette, vmin=0, vmax=550, edgecolors="white", linewidth=2)
    ax.invert_yaxis()
    ax.axhline(5, color="white", linewidth=5)
    days = ["Pn", "Wt", "Śr", "Cz", "Pt", "So", "Nd"] if polish else [
        "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"
    ]
    ax.set_yticks(np.arange(7) + 0.5, days)
    ax.set_xticks(np.arange(24) + 0.5, [f"{hour:02d}" for hour in range(24)])
    ax.tick_params(length=0, pad=8, labelsize=12, colors=NAVY)
    ax.spines[:].set_visible(False)

    for day, hour in means.idxmax(axis=1).items():
        ax.text(hour + 0.5, day + 0.5, f"{means.loc[day, hour]:.0f}", ha="center",
                va="center", color="white", weight="bold", fontsize=12)

    if polish:
        fig.text(0.07, 0.925, "Średnia liczba wypożyczeń na godzinę",
                 fontsize=16, weight="bold", color=NAVY)
        fig.text(0.07, 0.85, "Liczby wskazują szczyt każdego dnia tygodnia • Bez świąt",
                 fontsize=11, color=NAVY)
    else:
        fig.text(0.07, 0.9, "Average rentals by day and hour", fontsize=16, weight="bold", color=NAVY)
    scale = fig.colorbar(grid, cax=fig.add_axes([0.60, 0.92, 0.37, 0.03]),
                         orientation="horizontal", ticks=[0, 100, 200, 300, 400, 500, 550])
    scale.outline.set_visible(False)
    scale.ax.tick_params(length=0, colors=NAVY, labelsize=10)
    fig.savefig(FIGURES / ("tydzien.png" if polish else "weekly-heatmap.png"), dpi=180)
    plt.close(fig)


def morning_comparison(workdays, weekends, *, polish=False):
    groups = ["registered", "casual"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 3.4 if polish else 2.7), sharey=True)
    fig.subplots_adjust(left=0.12, right=0.96, top=0.63 if polish else 0.75,
                        bottom=0.18, wspace=0.16)
    if polish:
        fig.text(0.02, 0.89, "Mediana wypożyczeń od 7:00 do 9:59",
                 fontsize=16, weight="bold", color=NAVY)
        fig.text(0.98, 0.89, "Zmiana w weekend względem dni roboczych • Różne skale",
                 ha="right", fontsize=11, color=NAVY)
    days = ["Dni robocze", "Weekendy"] if polish else ["Workdays", "Weekends"]
    titles = ["Zarejestrowani", "Okazjonalni"] if polish else ["Registered", "Casual"]
    for ax, group, title, color, step in zip(axes, groups, titles, [TEAL, ORANGE], [250, 20]):
        values = [workdays[group], weekends[group]]
        bars = ax.barh(days, values, color=color, height=0.53)
        labels = [f"{value:g}" for value in values]
        if polish:
            labels = [label.replace(".", ",") for label in labels]
            change = weekends[group] / workdays[group] - 1
            title = f"{title}   {change:+.0%}".replace("-", "−")
        ax.bar_label(bars, labels=labels, padding=6, fontsize=14, color=NAVY, weight="bold")
        ax.set_title(title, loc="left", fontsize=16, color=color, weight="bold", pad=10)
        ax.set_xticks(np.arange(5) * step)
        ax.set_xlim(0, 4.6 * step)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DFE9ED")
        ax.tick_params(length=0, pad=8, labelsize=12, colors=NAVY)
        ax.spines[:].set_visible(False)
    axes[0].invert_yaxis()
    fig.savefig(FIGURES / ("mediany.png" if polish else "morning-rentals.png"), dpi=180)
    plt.close(fig)


def chart_style():
    sns.set_theme(style="whitegrid", rc={
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "grid.color": "#E1E8ED", "text.color": NAVY, "axes.labelcolor": NAVY
    })


def label_peaks(ax, series, day, group, polish):
    hours = [series.idxmax()]
    if day == "Dzień roboczy" and group == "registered":
        hours.append(series.loc[7:9].idxmax())

    color = COLORS[group]
    for hour in hours:
        value = series[hour]
        ax.scatter(hour, value, color=color, s=52, edgecolor="white", zorder=3)
        label = f"{hour:02d}:00"
        offset = (0, 9)
        if day == "Weekend" and group == "registered":
            offset = (30, -35) if polish else (0, -25)
        if polish:
            percent = f"{value:.2f}%".replace(".", ",")
            label += f" · {percent}"
        if day == "Dzień roboczy" and group == "casual":
            # Both groups peak at 17:00. Label that hour only once.
            if not polish:
                continue
            label = percent
            offset = (8, -67)
        ax.annotate(label, xy=(hour, value), xytext=offset, textcoords="offset points",
                    ha="center", color=color, fontsize=11, fontweight="bold")


@plt.rc_context()
def hourly_profiles(shares, *, polish=False):
    chart_style()
    panels = ["Dni robocze", "Weekendy"] if polish else ["Workdays", "Weekends"]
    labels = RIDERS if polish else {"registered": "Registered", "casual": "Casual"}
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(11, 4.6))
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.18, top=0.78, wspace=0.12)

    for ax, day, title in zip(axes, DAY_TYPES, panels):
        for group, color in COLORS.items():
            series = shares.loc[day, group]
            style = "-" if group == "registered" else "--"
            ax.plot(series.index, series, color=color, ls=style, lw=2.7, label=labels[group])
            label_peaks(ax, series, day, group, polish)
        ax.set_title(title, loc="left", fontsize=15, fontweight="bold")
        ax.set(xlim=(0, 23), ylim=(0, 14), xticks=[0, 4, 8, 12, 16, 20, 23],
               xlabel="Godzina" if polish else "Hour of day")
        ax.yaxis.set_major_formatter("{x:.0f}%")
        ax.grid(axis="x", visible=False)

    axes[0].set_ylabel("Udział wypożyczeń" if polish else "Share of rentals")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2,
               frameon=False, handlelength=3)
    fig.savefig(FIGURES / ("profile.png" if polish else "hourly-profiles.png"), dpi=180)
    plt.close(fig)


@plt.rc_context()
def morning_boxplot(mornings):
    chart_style()
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), layout="constrained")
    for ax, group in zip(axes, RIDERS):
        sns.boxplot(data=mornings, x=group, y="typ", order=DAY_TYPES, ax=ax,
                    color=COLORS[group], width=0.48, linewidth=1.5,
                    medianprops={"color": "white", "linewidth": 2.5})
        ax.set_title(RIDERS[group], loc="left", fontweight="bold", color=COLORS[group])
        ax.set(xlabel="Wypożyczenia od 7:00 do 9:59", ylabel="", xlim=(0, None))
        ax.grid(axis="y", visible=False)
    fig.suptitle("Rozkład porannych wypożyczeń   •   Biała kreska to mediana, pudełko obejmuje środkowe 50%",
                 fontsize=12, fontweight="bold")
    fig.savefig(FIGURES / "poranki.png", dpi=180)
    plt.close(fig)


@plt.rc_context()
def hourly_histogram(rentals):
    chart_style()
    bins = np.arange(0, 1001, 50)
    counts, _ = np.histogram(rentals["cnt"], bins=bins)
    assert counts.sum() == len(rentals)
    mean = rentals["cnt"].mean()
    median = rentals["cnt"].median()
    fig, ax = plt.subplots(figsize=(9, 3.7), layout="constrained")
    sns.histplot(data=rentals, x="cnt", bins=bins, color=NAVY, alpha=0.92, ax=ax)
    ax.axvline(median, color=ORANGE, lw=2.5, label=f"Mediana {median:.0f}")
    ax.axvline(mean, color=TEAL, lw=2.5, ls="--", label=f"Średnia {mean:.2f}".replace(".", ","))
    ax.set(xlim=(0, 1000), xticks=range(0, 1001, 100),
           xlabel="Liczba wypożyczeń w godzinie", ylabel="Liczba godzin")
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False)
    share = f"{rentals['cnt'].lt(50).mean():.1%}".replace(".", ",")
    ax.set_title(f"W {share} godzin odnotowano mniej niż 50 wypożyczeń",
                 loc="left", fontweight="bold", pad=14)
    fig.savefig(FIGURES / "histogram.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    data = pd.read_csv(FIGURES.parent / "data/hour.csv", parse_dates=["dteday"])
    non_holidays = data.loc[data["holiday"].eq(0)]
    mornings = non_holidays.loc[non_holidays["hr"].between(7, 9)]
    totals = mornings.groupby(["workingday", "dteday"])[["registered", "casual"]].sum(min_count=3)
    medians = totals.groupby(level="workingday").median()
    for polish in (False, True):
        weekly_heatmap(non_holidays, polish=polish)
        morning_comparison(medians.loc[1], medians.loc[0], polish=polish)
