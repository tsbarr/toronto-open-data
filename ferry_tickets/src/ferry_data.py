"""
ferry_data.py

Build one complete Toronto Island ferry ticket dataset from the City of
Toronto Open Data API plus a local archive of older data.

Why: on 2026-12-06 the package's active datastore held only data from
2024-09-28 onward. The local archive (downloaded 2024-10-24) holds the
history from 2015-05-01. Where both sources have the same timestamp,
the API row wins, because the City revises recent counts.
"""

from pathlib import Path

import pandas as pd

VALUE_COLS = ['Timestamp', 'Redemption Count', 'Sales Count']


def load_api_resources(api) -> pd.DataFrame:
    """
    Load every tabular resource in the package and stack them.

    Args:
        api: TorontoOpenDataAPI instance for the ferry package

    Returns:
        DataFrame with VALUE_COLS plus a 'source' column
    """
    frames = []
    for resource in api.package_metadata['resources']:
        file_format = resource.get('format', '').lower()
        if not (resource.get('datastore_active') or file_format == 'csv'):
            continue
        df = api.get_resource_data(resource_idx=resource['position'])
        missing = set(VALUE_COLS) - set(df.columns)
        if missing:
            print(f"Skipped '{resource['name']}': no {sorted(missing)}")
            continue
        frames.append(
            df[VALUE_COLS].assign(source=f"api: {resource['name']}")
        )
        print(f"Loaded '{resource['name']}': {len(df):,} rows")
    if not frames:
        raise ValueError('No resource with ferry ticket counts found.')
    # The package offers the same data as a datastore and as file
    # downloads; keep one row per timestamp, from the first resource
    api_df = _parse(pd.concat(frames, ignore_index=True))
    before = len(api_df)
    api_df = api_df.drop_duplicates('Timestamp', keep='first')
    print(f"Kept {len(api_df):,} unique timestamps "
          f"({before - len(api_df):,} repeated across resources)")
    return api_df.reset_index(drop=True)


def load_archive(path: Path) -> pd.DataFrame:
    """Read the local archive, keeping only the value columns."""
    df = pd.read_csv(path, usecols=VALUE_COLS)
    print(f"Loaded archive '{Path(path).name}': {len(df):,} rows")
    return df.assign(source='archive')


def _parse(df: pd.DataFrame) -> pd.DataFrame:
    """Parse Timestamp whether it has a 'T' separator or a space."""
    return df.assign(
        Timestamp=pd.to_datetime(df['Timestamp'], format='ISO8601')
    )


def compare_overlap(
    api_df: pd.DataFrame,
    archive_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Compare counts where both sources share a timestamp.

    Returns:
        Rows where the counts differ, with both versions side by side
    """
    merged = _parse(api_df).merge(
        _parse(archive_df),
        on='Timestamp',
        suffixes=(' api', ' archive')
    )
    differs = (
        (merged['Sales Count api'] != merged['Sales Count archive'])
        | (merged['Redemption Count api']
           != merged['Redemption Count archive'])
    )
    print(
        f"Overlap: {len(merged):,} timestamps, "
        f"{differs.sum():,} with different counts "
        f"({differs.mean():.1%})"
    )
    return merged[differs].drop(columns=['source api', 'source archive'])


def combine_sources(
    api_df: pd.DataFrame,
    archive_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Stack both sources and keep one row per timestamp (API first).

    Returns:
        DataFrame sorted newest first, like the API, with 'source'
    """
    combined = _parse(pd.concat([api_df, archive_df], ignore_index=True))
    combined['priority'] = (combined['source'] == 'archive').astype(int)
    combined = (
        combined
        .sort_values(['Timestamp', 'priority'])
        .drop_duplicates('Timestamp', keep='first')
        .drop(columns='priority')
        .sort_values('Timestamp', ascending=False)
        .reset_index(drop=True)
    )
    combined.insert(0, '_id', range(1, len(combined) + 1))
    return combined


def coverage_report(df: pd.DataFrame, min_gap_days: int = 3) -> None:
    """Print date range, rows by source and year, and long gaps."""
    ts = df['Timestamp']
    print(f"{len(df):,} rows, {ts.min()} to {ts.max()}\n")
    print(df['source'].value_counts().to_string(), '\n')
    print(
        df.groupby(ts.dt.year)
        .agg(rows=('Timestamp', 'size'),
             first=('Timestamp', 'min'),
             last=('Timestamp', 'max'))
        .to_string(),
        '\n'
    )
    days = pd.Series(sorted(ts.dt.normalize().unique()))
    gaps = days.diff().dt.days
    long_gaps = pd.DataFrame({
        'gap_ends': days[gaps >= min_gap_days],
        'days_without_data': gaps[gaps >= min_gap_days] - 1
    })
    if long_gaps.empty:
        print(f"No gaps of {min_gap_days} or more days.")
    else:
        print(f"Gaps of {min_gap_days} or more days:")
        print(long_gaps.to_string(index=False))
