import pandas as pd
from pathlib import Path

def test_dataset_schema_and_quality():
    p=Path(__file__).resolve().parents[1]/"data"/"healthcare_encounters.csv"
    df=pd.read_csv(p)
    expected={"encounter_id","visit_date","department","admission_type","age_group","gender","wait_time_minutes","length_of_stay_days","bed_occupied","readmitted_30d","outcome","insurance_type"}
    assert expected.issubset(df.columns)
    assert len(df)==1200
    assert df.encounter_id.is_unique
    assert df.isna().sum().sum()==0
    assert df.wait_time_minutes.ge(0).all()
    assert df.length_of_stay_days.gt(0).all()
    assert set(df.bed_occupied.unique()).issubset({0,1})
    assert set(df.readmitted_30d.unique()).issubset({0,1})
