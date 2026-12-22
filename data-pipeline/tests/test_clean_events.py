from pathlib import Path

import polars as pl


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "clean_events.csv"
)


def test_row_count_is_880():
    df = pl.read_csv(DATA_FILE)
    assert df.height == 880


def test_no_null_developer_id():
    df = pl.read_csv(DATA_FILE)
    assert df["developer_id"].null_count() == 0


def test_only_four_developer_ids():
    df = pl.read_csv(DATA_FILE)
    assert df["developer_id"].n_unique() == 4