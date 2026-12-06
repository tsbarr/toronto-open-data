"""
blog_charts.py

Three static charts for the ferry blog post, saved as PNG files.
Each function takes the merged ticket data (ferry_ticket_data.csv)
and returns the matplotlib figure.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import pandas as pd

# Palette: two categorical hues plus text and grid inks
BLUE = '#257de0'
ORANGE = '#f47230'
INK = '#191919'
INK_2 = '#666666'
GRID = '#e6e6e6'

SOURCE = (
    'Source: City of Toronto Open Data, Toronto Island Ferry Ticket '
    'Counts (2015-05-01 to 2026-12-04).'
)


def _prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Add date parts used by all three charts."""
    ts = pd.to_datetime(df['Timestamp'])
    return df.assign(
        date=ts.dt.normalize(),
        year=ts.dt.year,
        month=ts.dt.month,
        hour=ts.dt.hour,
        weekend=ts.dt.dayofweek >= 5
    )


def _style(ax, title: str, subtitle: str) -> None:
    """Shared look: left-aligned title, light y grid, no box."""
    ax.set_title(subtitle, loc='left', fontsize=9, color=INK_2, pad=8)
    ax.figure.suptitle(
        title, x=0.02, ha='left', fontsize=12,
        fontweight='bold', color=INK
    )
    ax.grid(axis='y', color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ['top', 'right', 'left']:
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_color(INK_2)
    ax.tick_params(colors=INK_2, labelsize=9, length=0)


def _finish(fig, path) -> None:
    """Add the source line and save if a path is given."""
    fig.text(0.02, 0.01, SOURCE, fontsize=7.5, color=INK_2)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    if path:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, dpi=200)


def plot_yearly(df: pd.DataFrame, path=None):
    """Bar chart of redemptions per year, partial years lighter."""
    d = _prepare(df)
    yearly = d.groupby('year')['Redemption Count'].sum() / 1e6
    partial = {yearly.index.min(), yearly.index.max()}

    fig, ax = plt.subplots(figsize=(8, 4.5))
    colors = [BLUE if y not in partial else '#a9cbf3' for y in yearly.index]
    ax.bar(yearly.index, yearly.values, color=colors, width=0.7)

    notes = {2017: 'Island flood\nclosure', 2020: 'Pandemic'}
    for year, label in notes.items():
        ax.annotate(
            label, xy=(year, yearly[year]), xytext=(0, 6),
            textcoords='offset points', ha='center', fontsize=8,
            color=INK
        )
    for year in partial:
        ax.annotate(
            'partial\nyear', xy=(year, yearly[year]), xytext=(0, 6),
            textcoords='offset points', ha='center', fontsize=8,
            color=INK_2
        )

    ax.set_xticks(yearly.index)
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_major_formatter(lambda v, _: f'{v:.1f}M')
    ax.set_ylim(0, yearly.max() * 1.2)
    _style(
        ax,
        'Ferry ridership hit new highs in 2025 and 2026',
        'Tickets redeemed per year, in millions (2015 from May 1; '
        '2026 to Dec 4)'
    )
    _finish(fig, path)
    return fig


def plot_monthly(df: pd.DataFrame, path=None):
    """Bar chart of average daily redemptions by month."""
    d = _prepare(df)
    daily = (
        d.groupby(['date', 'month'])['Redemption Count']
        .sum()
        .reset_index()
    )
    by_month = daily.groupby('month')['Redemption Count'].mean()
    labels = pd.date_range('2024-01-01', periods=12, freq='MS')

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(labels.strftime('%b'), by_month.values, color=BLUE, width=0.7)
    for month in [1, 8]:
        ax.annotate(
            f'{by_month[month]:,.0f}', xy=(month - 1, by_month[month]),
            xytext=(0, 4), textcoords='offset points', ha='center',
            fontsize=8, color=INK
        )
    ax.yaxis.set_major_formatter(lambda v, _: f'{v:,.0f}')
    _style(
        ax,
        'Summer days are about 17 times busier than winter days',
        'Average tickets redeemed per day, by month, 2015 to 2026 '
        '(July and August vs December to February)'
    )
    _finish(fig, path)
    return fig


def plot_hourly(df: pd.DataFrame, path=None):
    """Two panels: weekday vs weekend all year, off-season weekdays."""
    d = _prepare(df)
    by_hour = (
        d.groupby(['date', 'weekend', 'hour'])['Redemption Count'].sum()
        .groupby(['weekend', 'hour']).mean()
        .unstack('weekend')
        .loc[6:21]
    )
    off = d[d['month'].isin([11, 12, 1, 2, 3]) & ~d['weekend']]
    off_by_hour = (
        off.groupby(['date', 'hour'])['Redemption Count'].sum()
        .groupby('hour').mean()
        .loc[6:21]
    )
    hour_labels = {h: (f'{h % 12 or 12} {"AM" if h < 12 else "PM"}')
                   for h in range(6, 22, 3)}

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10, 4.5), gridspec_kw={'width_ratios': [3, 2]}
    )
    for col, color, name in [(True, ORANGE, 'Weekend'),
                             (False, BLUE, 'Weekday')]:
        s = by_hour[col]
        ax1.plot(s.index, s.values, color=color, linewidth=2,
                 marker='o', markersize=4, label=name)
        ax1.annotate(name, xy=(s.idxmax(), s.max()), xytext=(0, 8),
                     textcoords='offset points', ha='center',
                     fontsize=8, color=INK)
    ax1.legend(frameon=False, fontsize=8, loc='upper right')
    _style(ax1, 'Weekends peak at 1 PM; off-season weekdays look '
           'like commuting',
           'All year: average tickets redeemed per hour')

    ax2.plot(off_by_hour.index, off_by_hour.values, color=BLUE,
             linewidth=2, marker='o', markersize=4)
    ax2.set_title('November to March weekdays only (own scale)',
                  loc='left', fontsize=9, color=INK_2, pad=8)
    ax2.grid(axis='y', color=GRID, linewidth=0.8)
    ax2.set_axisbelow(True)
    for side in ['top', 'right', 'left']:
        ax2.spines[side].set_visible(False)
    ax2.spines['bottom'].set_color(INK_2)
    ax2.tick_params(colors=INK_2, labelsize=9, length=0)
    ax2.set_ylim(0, off_by_hour.max() * 1.2)

    for ax in (ax1, ax2):
        ax.set_xticks(list(hour_labels))
        ax.set_xticklabels(hour_labels.values())
    _finish(fig, path)
    return fig
