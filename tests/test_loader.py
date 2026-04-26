from src.data.loader import DataLoader

def test_loader():
    loader = DataLoader()
    df = loader.load("tests/test_data/protein_survey_sample.csv")

    # 🔍 OBSERVABILITY (IMPORTANT FOR SAAS)
    print("\n=== DATA LOADED SUCCESSFULLY ===")
    print("\nShape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nPreview:")
    print(df.head())

    # validations
    assert df is not None
    assert len(df.columns) > 0
    assert df.shape[0] > 0

    print("\n✅ Loader test passed")


if __name__ == "__main__":
    test_loader()