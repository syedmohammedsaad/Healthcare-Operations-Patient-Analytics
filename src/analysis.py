from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "healthcare_encounters.csv"
OUT = Path(__file__).resolve().parents[1] / "outputs"
def main():
    df = pd.read_csv(DATA, parse_dates=["visit_date"])
    summary = df.groupby("department").agg(
        encounters=("encounter_id", "count"),
        avg_wait_minutes=("wait_time_minutes", "mean"),
        avg_length_of_stay_days=("length_of_stay_days", "mean"),
        readmission_rate=("readmitted_30d", "mean"),
        bed_use_proxy=("bed_occupied", "mean"),
    ).reset_index()
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT / "department_summary.csv", index=False)
    print(summary.round(3).to_string(index=False))
if __name__ == "__main__":
    main()
