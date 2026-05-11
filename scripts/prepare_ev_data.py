from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"


def normalize_columns(df):
    df = df.copy()
    df.columns = [
        c.strip()
        .lower()
        .replace(" ", "_")
        .replace("/", "_")
        .replace("-", "_")
        .replace(".", "")
        for c in df.columns
    ]
    return df


def clean_numeric(series):
    return (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("%", "", regex=False)
        .str.strip()
        .replace({"": pd.NA, "nan": pd.NA})
        .astype(float)
    )


def main():
    csv_files = list(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"No raw CSV found in {RAW_DIR}. Download EV datasets from data.gov.in and place CSV files in data/raw."
        )

    PROCESSED.mkdir(parents=True, exist_ok=True)
    cleaned_files = []
    for file in csv_files:
        df = pd.read_csv(file)
        df = normalize_columns(df)
        for col in df.columns:
            if any(word in col for word in ["count", "number", "vehicles", "registered", "sold", "total"]):
                try:
                    df[col] = clean_numeric(df[col])
                except Exception:
                    pass
        out = PROCESSED / f"{file.stem.lower().replace(' ', '_')}_clean.csv"
        df.to_csv(out, index=False)
        cleaned_files.append(out.name)

    print("Processed files:")
    for name in cleaned_files:
        print(f"- {name}")


if __name__ == "__main__":
    main()

