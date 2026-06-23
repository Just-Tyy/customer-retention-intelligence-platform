-- CUSTOMERS TABLE
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    gender TEXT,
    age INTEGER,
    married TEXT,
    number_of_dependents INTEGER,
    city TEXT,
    state TEXT
);

-- CONTRACTS TABLE
CREATE TABLE IF NOT EXISTS contracts (
    customer_id TEXT,
    tenure_months INTEGER,
    contract_type TEXT,
    offer TEXT,
    number_of_referrals INTEGER,

    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
);

-- SERVICES TABLE
CREATE TABLE IF NOT EXISTS services (
    customer_id TEXT,
    phone_service TEXT,
    multiple_lines TEXT,
    internet_service TEXT,
    internet_type TEXT,
    online_security TEXT,
    online_backup TEXT,
    device_protection_plan TEXT,
    premium_tech_support TEXT,
    streaming_tv TEXT,
    streaming_movies TEXT,
    streaming_music TEXT,
    unlimited_data TEXT,

    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
);

-- BILLING TABLE TABLE
CREATE TABLE IF NOT EXISTS billing (
    customer_id TEXT,
    monthly_charge REAL,
    total_charges REAL,
    total_refunds REAL,
    total_revenue,
    payment_method TEXT,
    paperless_billing TEXT,

    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
);

-- CHURN TABLE
CREATE TABLE IF NOT EXISTS churn (
    customer_id TEXT,
    customer_status TEXT,
    churn_label TEXT,
    churn_score INTEGER,
    churn_category TEXT,
    churn_reason TEXT,
    
    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
);