-- Transaction value by type
SELECT transaction_type, COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions GROUP BY transaction_type ORDER BY total_amount DESC;

-- Daily transaction totals
SELECT transaction_date, COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS daily_amount
FROM transactions GROUP BY transaction_date ORDER BY transaction_date;

-- Currency totals
SELECT currency, COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions GROUP BY currency ORDER BY currency;
