
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


# Broad data-entry checks, not clinical reference ranges.
NUMERIC_RULES = {
    "age_years": (0, 120),
    "glucose_mmol_l": (0, 100),
    "bicarbonate_mmol_l": (0, 60),
    "length_of_stay_days": (0, None),
}


def make_synthetic_data() -> pd.DataFrame:
    """Generate fictional demonstration records."""
    return pd.DataFrame({
        "study_id": ["DEMO001", "DEMO002", "DEMO003",
                     "DEMO004", "DEMO005"],
        "age_years": [24, 38, 51, 29, 44],
        "sex": ["F", "M", "F", "M", "F"],
        "glucose_mmol_l": [28.4, 19.8, 31.2, None, 23.6],
        "bicarbonate_mmol_l": [8, 12, 6, 10, 14],
        "length_of_stay_days": [3, 2, 5, 4, 3],
    })


def load_data(input_path: str | None):
    """Load a CSV or use fictional demonstration data."""
    if input_path is None:
        return make_synthetic_data(), "synthetic demonstration data"

    path = Path(input_path)
    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")

    return pd.read_csv(path), str(path)


def quality_report(data: pd.DataFrame) -> pd.DataFrame:
    """Summarise missing values and unique values."""
    return pd.DataFrame({
        "missing_values": data.isna().sum(),
        "missing_percent": (data.isna().mean() * 100).round(1),
        "unique_values": data.nunique(dropna=True),
    }).rename_axis("variable").reset_index()


def validation_issues(data: pd.DataFrame) -> pd.DataFrame:
    """Identify duplicate IDs and out-of-range data entries."""
    issues = []

    if "study_id" in data.columns:
        duplicates = (
            data["study_id"].notna()
            & data["study_id"].duplicated(keep=False)
        )

        for row, value in data.loc[duplicates, "study_id"].items():
            issues.append({
                "row_number": row + 2,
                "variable": "study_id",
                "value": value,
                "issue": "Duplicate study_id",
            })

    for column, (minimum, maximum) in NUMERIC_RULES.items():
        if column not in data.columns:
            continue

        numeric = pd.to_numeric(data[column], errors="coerce")

        invalid = data[column].notna() & numeric.isna()

        for row, value in data.loc[invalid, column].items():
            issues.append({
                "row_number": row + 2,
                "variable": column,
                "value": value,
                "issue": "Value is not numeric",
            })

        outside = numeric.notna()

        if minimum is not None:
            outside &= numeric < minimum

        if maximum is not None:
            outside &= numeric > maximum

        for row, value in data.loc[outside, column].items():
            issues.append({
                "row_number": row + 2,
                "variable": column,
                "value": value,
                "issue": "Outside configured data-check range",
            })

    return pd.DataFrame(
        issues,
        columns=["row_number", "variable", "value", "issue"]
    )


def descriptive_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Generate descriptive statistics."""
    numeric = data.select_dtypes(include="number")

    if numeric.empty:
        return pd.DataFrame({
            "message": ["No numeric columns available."]
        })

    return numeric.describe().round(2).rename_axis(
        "statistic"
    ).reset_index()


def export_report(data: pd.DataFrame, output_path: str):
    """Export results to an Excel workbook."""
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        data.to_excel(writer, sheet_name="Data", index=False)

        quality_report(data).to_excel(
            writer, sheet_name="Data quality", index=False
        )

        validation_issues(data).to_excel(
            writer, sheet_name="Validation issues", index=False
        )

        descriptive_summary(data).to_excel(
            writer, sheet_name="Summary", index=False
        )


def main():
    parser = argparse.ArgumentParser(
        description="Clinical research data-quality assessment tool."
    )

    parser.add_argument(
        "--input",
        help="Path to the input CSV file."
    )

    parser.add_argument(
        "--output",
        default="clinical_data_quality_report.xlsx",
        help="Excel report output filename."
    )

    args = parser.parse_args()

    data, source = load_data(args.input)

    print(f"DATA SOURCE: {source}")
    print(f"ROWS: {len(data)}")
    print(f"COLUMNS: {len(data.columns)}")

    print("\nDATA QUALITY REPORT")
    print(quality_report(data).to_string(index=False))

    print("\nVALIDATION ISSUES")
    issues = validation_issues(data)

    if issues.empty:
        print("No issues detected by configured checks.")
    else:
        print(issues.to_string(index=False))

    export_report(data, args.output)

    print(f"\nExcel report saved to: {args.output}")


if __name__ == "__main__":
    main()
