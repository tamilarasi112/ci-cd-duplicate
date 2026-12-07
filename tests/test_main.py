import sys
import os

import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from main import load_and_process_data


def test_no_duplicates():
    df = load_and_process_data("data/dataset.csv", "data/test_processed_dataset.csv")
    assert df.duplicated().sum() == 0, "Duplicate rows were not fully removed"


def test_unique_rows_are_kept():
    original = pd.read_csv("data/dataset.csv")
    df = load_and_process_data("data/dataset.csv", "data/test_processed_dataset.csv")
    assert len(df) == len(original.drop_duplicates()), "Some unique rows were lost"
