SELECT
    division,
    DATE_TRUNC('month', date)::DATE AS month,
    ROUND(AVG(cpi_index), 2) AS average_cpi,
    ROUND(MIN(cpi_index), 2) AS minimum_cpi,
    ROUND(MAX(cpi_index), 2) AS maximum_cpi,
    COUNT(cpi_index) AS available_observations,
    COUNT(*) AS total_observations

FROM {{ ref('stg_cpi') }}

GROUP BY
    division,
    DATE_TRUNC('month', date)::DATE