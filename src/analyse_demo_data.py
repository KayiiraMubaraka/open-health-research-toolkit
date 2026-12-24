from __future__ import annotations

import pandas as pd


def make_synthetic_data() -> pd.DataFrame:
    # Entirely fictional records for software demonstration.
    return pd.DataFrame(
        {
            "study_id": ["DEMO001", "DEMO002", "DEMO003", "DEMO004", "DEMO005"],
            "age_years": [24, 38, 51, 29, 44],
            "sex": ["F", "M", "F", "M", "F"],
            "glucose_mmol_l": [28.4, 19.8, 31.2, None, 23.6],
            "bicarbonate_mmol_l": [8, 12, 6, 10, 14],
            "length_of_stay_days": [3, 2, 5, 4, 3],
        }
    )


def quality_report(data: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "missing_values": data.isna().sum(),
            "missing_percent": (data.isna().mean() * 100).round(1),
            "unique_values": data.nunique(dropna=True),
        }
    )


def main() -> None:
    data = make_synthetic_data()
    print("SYNTHETIC DEMONSTRATION DATA")
    print(data.to_string(index=False))
    print("\nDATA QUALITY REPORT")
    print(quality_report(data).to_string())
    print("\nDESCRIPTIVE SUMMARY")
    print(data[["age_years", "glucose_mmol_l", "bicarbonate_mmol_l",
                "length_of_stay_days"]].describe().round(2).to_string())


if __name__ == "__main__":
    main()
