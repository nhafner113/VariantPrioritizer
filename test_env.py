import cyvcf2
import pandas as pd
import pytest


def test_imports_and_versions():
    assert cyvcf2 is not None
    assert hasattr(pd, "DataFrame")
    assert pytest.__version__ is not None


if __name__ == "__main__":
    df = pd.DataFrame({"variant": ["rs123", "rs456"], "qual": [99.0, 42.5]})
    print("pandas version:", pd.__version__)
    print("pytest version:", pytest.__version__)
    print("cyvcf2 loaded:", cyvcf2.__name__)
    print(df)