# Scenario: Customer transaction data
# You are given a DataFrame containing customer transaction records. The data comes from multiple sources, so it contains
# missing values, duplicate records, inconsistent categorical values, and potentially invalid data.

# Start with this dataset:

import numpy as np
import pandas as pd

df = pd.DataFrame({
    "transaction_id": [
        1001, 1002, 1003, 1004, 1005,
        1006, 1007, 1008, 1009, 1010,
        1011, 1012, 1013, 1014, 1015, 1001
    ],
    "customer": [
        "Alice", "Bob", "Charlie", "David", "Alice",
        "Eve", "Frank", "Grace", "Bob", "Henry",
        "Ivy", "Jack", "Charlie", "Kate", "Leo", "Alice"
    ],
    "age": [
        25, 35, np.nan, 42, 25,
        17, 29, 65, 35, np.nan,
        31, 45, 38, 22, 150, 25
    ],
    "city": [
        "New York", "Boston", "Chicago", "Boston", "New York",
        "Seattle", "Chicago", "New York", "Boston", "Miami",
        "Seattle", "Miami", "Chicago", "Boston", None, "Cancoon"
    ],
    "amount": [
        120.50, 250.00, 75.00, np.nan, 120.50,
        45.00, 300.00, 500.00, 250.00, 80.00,
        np.nan, 175.00, 75.00, 90.00, 1000.00, 231.45
    ],
    "status": [
        "completed", "completed", "pending", "completed",
        "completed", "cancelled", "completed", "completed",
        "completed", "pending", "completed", "completed",
        "pending", "completed", "completed", "completed"
    ]
})

#################################################################################################################################
# Requirements

# Implement a function named clean_transactions(df) that accepts this DataFrame and returns a cleaned DataFrame.

# Task 1 — Remove duplicate transactions
# Remove duplicate transaction records based on transaction_id.
# - Retain the first occurrence.
# - Do not assume that the DataFrame's index is unique or sequential.

# Task 2 — Handle invalid and missing ages
# - Treat ages below 18 or above 100 as invalid.
# - Convert invalid ages to missing values.
# - Impute missing ages using the median of the remaining valid ages.
# - Preserve the age column's numeric dtype.

# Task 3 — Handle missing transaction amounts
# - Replace missing amounts with the median transaction amount.
# - Calculate the median after removing duplicate transactions.
# - Do not modify the input DataFrame.

# Task 4 — Normalize city values
# Map the following city names to their abbreviations:
# City	        Abbreviation
# New York	    NYC
# Boston	    BOS
# Chicago	    CHI
# Seattle	    SEA
# Miami	        MIA
# - Preserve missing city values.
# - Preserve unrecognized city names rather than converting them to missing values.

# Task 5 — Categorize customers by age
# Add an age_group column with the following categories:
# Age range	            Category
# 18–25 inclusive	    Young
# 26–40 inclusive	    Adult
# 41–100 inclusive	    Senior

# Use pd.cut() with explicit bin boundaries and labels.

# Task 6 — Create a reproducible random sample
# After completing the cleaning steps, return a reproducible random sample containing 80% of the remaining records.
# - Use random_state=42.
# - Preserve the sampled rows' original index labels.
# - Do not reset the index.

#################################################################################################################################
# Expected Output
# Your function should return a DataFrame with these columns:
#   - "transaction_id",
#   - "customer",
#   - "age",
#   - "city",
#   - "amount",
#   - "status",
#   - "age_group"

#################################################################################################################################
# Constraints
# The returned DataFrame should satisfy all of the following:
#   1. Do not mutate the input DataFrame
#   2. Avoid unnecessary loops
#   3. Prefer vectorized Pandas operations
#   4. Do not hardcode the expected median values
#   5. Keep the implementation reasonably concise and readable
#   6. You may use intermediate variables to make the logic easier to understand

#################################################################################################################################
def clean_transactions(df):
    # Task 1
    clean_df = df.drop_duplicates(subset='transaction_id')
    # Improvement
    # clean_df = df.drop_duplicates(subset='transaction_id').copy()
    # Why?
    # Because this makes intention explicit and unambiguous, and it avoids potential `SettingWithCopyWarning` issues in older Pandas versions

    # Task 2
    clean_df.loc[(clean_df['age'] < 18) | (clean_df['age'] > 100), 'age'] = np.nan
    clean_df['age'] = clean_df['age'].fillna(clean_df['age'].median())

    # Task 3
    clean_df['amount'] = clean_df['amount'].fillna(clean_df['amount'].median())

    # Task 4
    city_normalization = {
        'New York': 'NYC',
        'Boston':   'BOS',
        'Chicago':  'CHI',
        'Seattle':  'SEA',
        'Miami':    'MIA'
    }
    # Incorrect - `map` converts any unrecognized city (missing from the normalization map) into NaN
    # clean_df['city'] = clean_df['city'].map(city_normalization)
    
    # Correction
    clean_df['city'] = clean_df['city'].replace(city_normalization)

    # Task 5
    clean_df['age_group'] = pd.cut(clean_df['age'], [17, 25, 40, 100], right=True, labels=['Young', 'Adult', 'Senior'])

    # Task 6
    return clean_df.sample(random_state=42, frac=0.8)

clean_transactions(df)