CREATE TABLE IF NOT EXISTS dwh.fact_daily_sales (
  event_date DATE PRIMARY KEY,
  total_amount NUMERIC
);
