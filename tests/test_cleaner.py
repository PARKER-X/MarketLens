from src.data.loader import DataLoader
from src.data.cleaner import DataCleaner


def test_cleaner():

    loader = DataLoader()
    df = loader.load("tests/test_data/protein_survey_sample.csv")

    cleaner = DataCleaner()
    cleaned_df = cleaner.clean(df)

    print("\n=== CLEANED DATA ===")
    print(cleaned_df.head())

    assert cleaned_df.isnull().sum().sum() == 0

    print("\n✅ Data cleaning passed")


if __name__ == "__main__":
    test_cleaner()