USE HospitalAnalytics;


-- 1. Dataset overview
SELECT 
    COUNT(*) AS total_encounters,
    COUNT(DISTINCT patient_nbr) AS unique_patients
FROM dbo.diabetic_data_cleaned;


-- 2. Readmission distribution
SELECT
    readmission_status,
    COUNT(*) AS encounters
FROM dbo.diabetic_data_cleaned
GROUP BY readmission_status
ORDER BY encounters DESC;


-- 3. Overall readmission rate
SELECT
    ROUND(
        SUM(CAST(readmitted_flag AS INT)) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM dbo.diabetic_data_cleaned;


-- 4. Readmission by age group

SELECT
    age_group,
    COUNT(*) AS total_encounters,
    SUM(CAST(readmitted_flag AS INT)) AS readmissions,
    ROUND(
        SUM(CAST(readmitted_flag AS INT)) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM dbo.diabetic_data_cleaned
GROUP BY age_group
ORDER BY readmission_rate_percentage DESC;


-- 5. Impact of previous inpatient visits on readmission

SELECT
    number_inpatient,
    COUNT(*) AS total_encounters,
    SUM(CAST(readmitted_flag AS INT)) AS readmissions,
    ROUND(
        SUM(CAST(readmitted_flag AS INT)) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM dbo.diabetic_data_cleaned
GROUP BY number_inpatient
ORDER BY number_inpatient;