-- Healthcare Operations & Patient Analytics (SQLite-compatible)
-- Synthetic educational dataset; not real patient data.
CREATE TABLE healthcare_encounters (
  encounter_id TEXT PRIMARY KEY, visit_date TEXT, department TEXT,
  admission_type TEXT, age_group TEXT, gender TEXT,
  wait_time_minutes INTEGER, length_of_stay_days REAL,
  bed_occupied INTEGER, readmitted_30d INTEGER, outcome TEXT, insurance_type TEXT
);

-- 1. Department volume and operational KPIs
SELECT department, COUNT(*) AS encounters,
       ROUND(AVG(wait_time_minutes),1) AS avg_wait_minutes,
       ROUND(AVG(length_of_stay_days),1) AS avg_length_of_stay_days,
       ROUND(AVG(readmitted_30d)*100,1) AS readmission_rate_pct
FROM healthcare_encounters GROUP BY department ORDER BY encounters DESC;

-- 2. Monthly encounter trend
SELECT substr(visit_date,1,7) AS month, COUNT(*) AS encounters
FROM healthcare_encounters GROUP BY month ORDER BY month;

-- 3. Admission type and waiting time
SELECT admission_type, COUNT(*) AS encounters,
       ROUND(AVG(wait_time_minutes),1) AS avg_wait_minutes
FROM healthcare_encounters GROUP BY admission_type;

-- 4. Outcome distribution
SELECT outcome, COUNT(*) AS encounters
FROM healthcare_encounters GROUP BY outcome ORDER BY encounters DESC;

-- 5. Age group mix
SELECT age_group, COUNT(*) AS encounters
FROM healthcare_encounters GROUP BY age_group ORDER BY encounters DESC;

-- 6. Bed-use proxy: flagged encounters / all encounters (not real occupancy)
SELECT department,
       ROUND(AVG(bed_occupied)*100,1) AS bed_use_proxy_pct
FROM healthcare_encounters GROUP BY department;
