# Data dictionary

All rows are synthetic. One row represents one simulated encounter. No patient names, contact details, addresses, or medical record identifiers are included.

| Field | Type | Definition |
|---|---|---|
| encounter_id | string | Synthetic unique encounter key (H00001 etc.). |
| visit_date | date | Simulated encounter date in 2025. |
| department | category | Simulated hospital department. |
| admission_type | category | Emergency, Urgent, or Elective. |
| age_group | category | Broad age band; not a date of birth. |
| gender | category | Simulated gender category, including not recorded. |
| wait_time_minutes | integer | Simulated minutes from arrival to care. |
| length_of_stay_days | decimal | Simulated duration of stay. |
| bed_occupied | integer | 1 when simulated stay is at least 1.5 days, otherwise 0. Proxy only. |
| readmitted_30d | integer | Simulated 30-day readmission flag (0/1). |
| outcome | category | Discharged, Readmitted, Transferred, or Deceased (simulated). |
| insurance_type | category | Public, Private, Self-pay, or Other. |

## Interpretation cautions
- The dataset is generated for demonstration, not sampled from a hospital.
- The bed_occupied field is not a true bed census or occupancy-rate measure.
- Readmission and outcome labels are simulated and must not be used to infer clinical quality.
