import pandas as pd
from src.stats.t_test import TTestEngine


def test_t_test():

    df = pd.DataFrame({
        "gender": ["Male", "Male", "Female", "Female", "Male", "Female"],
        "score": [4, 5, 3, 2, 4, 3]
    })

    engine = TTestEngine()

    result = engine.run(df, "gender", "score")

    print("\n=== T-TEST RESULT ===")
    print(result)

    assert "t_stat" in result
    assert "p_value" in result

    print("\n✅ T-test passed")


if __name__ == "__main__":
    test_t_test()