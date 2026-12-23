############
# Scenario #
############
# Continuation of E-commerce transaction analysis.
# 
# You are given a CSV file that contains transaction data (see `transactions.csv`).



################
# Requirements #
################
# Implement the following function:
# def analyze_transactions(
#     csv_path: str,
#     output_path: str
# ) -> pd.DataFrame:
#     ...
#
#
# Your function must:
# 1. Load the CSV file using Pandas.
# 2. Replace missing discounts with 0.
# 3. Calculate revenue for each transaction using:
#       quantity * unit_price * (1 - discount)
# 4. Filter out transactions with revenue below 100.
# 5. Group the remaining transactions by department.
# 6. Calculate the following metrics for each department:
#    - Total revenue
#    - Average transaction revenue
#    - Total quantity sold
#    - Number of transactions
# 7. Sort the results by total revenue in descending order.
# 8. Save the resulting DataFrame as a Parquet file without its index.
# 9. Return the resulting DataFrame.
#
#
# Bonus challenge:
# Assume the original CSV is 20 GB and cannot fit into memory.
# Explain how you would modify your implementation to process the file in chunks while still producing mathematically correct results.
#
#
# Interview constraints:
# - Prefer vectorized Pandas operations over row-by-row iteration.
# - Do not use iterrows() or apply() for revenue calculation.
# - Consider missing values and data types.
# - Aim for an implementation you could reasonably complete during a 45-minute pair-programming interview.

# import pandas as pd

# def analyze_transactions(
#     csv_path: str,
#     output_path: str
# ) -> pd.DataFrame:
#   # 1. Load the CSV file using Pandas
#   transactions: pd.DataFrame = pd.read_csv(csv_path)

#   # 2. Replace missing discounts with 0.
#   transactions['discount'] = transactions['discount'].fillna(0)
#   # print(transactions)

#   # 3. Calculate revenue for each transaction using:
#   #       quantity * unit_price * (1 - discount)
#   transactions['revenue'] = transactions['quantity'] * transactions['unit_price'] * (1 - transactions['discount'])
#   # print(transactions)

#   # 4. Filter out transactions with revenue below 100.
#   transactions = transactions[transactions['revenue'] >= 100]
#   # print(transactions)

#   # 5. Group the remaining transactions by department.
#   transactions_grouped_by_department: pd.DataFrameGroupBy = transactions.groupby('department', as_index=False)
#   # print(transactions_grouped_by_department.groups)

#   # 6. Calculate the following metrics for each department:
#   #    - Total revenue
#   #    - Average transaction revenue
#   #    - Total quantity sold
#   #    - Number of transactions
#   transactions_with_group_metrics: pd.DataFrame = transactions_grouped_by_department.agg(
#     revenue_total = pd.NamedAgg(column='revenue', aggfunc='sum'),
#     revenue_average = pd.NamedAgg(column='revenue', aggfunc='mean'),
#     quantity_total = pd.NamedAgg(column='quantity', aggfunc='sum'),
#     transaction_count = pd.NamedAgg(column='transaction_id', aggfunc='count')
#   )
#   # print(transactions_with_group_metrics)

#   # 7. Sort the results by total revenue in descending order.
#   sorted: pd.DataFrame = transactions_with_group_metrics.sort_values(by='revenue_total', ascending=False)
#   # print(sorted)

#   # 8. Save the resulting DataFrame as a Parquet file without its index.
#   sorted.to_parquet(output_path, index=False)

#   # 9. Return the resulting DataFrame.
#   return sorted

# print(analyze_transactions('./transactions.csv', './transactions.parquet'))


################################################################################################################################


# Bonus Challenge - process the file in batches

# First attempt
# import pandas as pd

# def batch_analyze_transactions(
#     csv_path: str,
#     output_path: str,
#     lines_per_chunk: int
# ) -> pd.DataFrame:
#   reader = pd.read_csv(csv_path, chunksize=lines_per_chunk)
#   transactions = pd.DataFrame()
#   for chunk in reader:
#     chunk['discount'] = chunk['discount'].fillna(0)
#     chunk['revenue'] = chunk['quantity'] * chunk['unit_price'] * (1 - chunk['discount'])
#     chunk = chunk[chunk['revenue'] >= 100]
#     transactions = pd.concat([transactions, chunk], ignore_index=True)

#   transactions_grouped_by_department: pd.DataFrameGroupBy = transactions.groupby('department', as_index=False)
#   transactions_with_group_metrics: pd.DataFrame = transactions_grouped_by_department.agg(
#     revenue_total = pd.NamedAgg(column='revenue', aggfunc='sum'),
#     revenue_average = pd.NamedAgg(column='revenue', aggfunc='mean'),
#     quantity_total = pd.NamedAgg(column='quantity', aggfunc='sum'),
#     transaction_count = pd.NamedAgg(column='transaction_id', aggfunc='count')
#   )
#   sorted: pd.DataFrame = transactions_with_group_metrics.sort_values(by='revenue_total', ascending=False)
#   sorted.to_parquet(output_path, index=False)
#   return sorted

# print(batch_analyze_transactions('./transactions.csv', './transactions.parquet', 4))



# Second attempt
import pandas as pd

def batch_analyze_transactions(
    csv_path: str,
    output_path: str,
    lines_per_chunk: int
) -> pd.DataFrame:
    reader = pd.read_csv(
        csv_path,
        chunksize=lines_per_chunk
    )

    # This differs from the first implementation - a dictionary is used to keep track of relevant totals for each department
    department_totals = {}

    for chunk in reader:
        chunk['discount'] = chunk['discount'].fillna(0)

        chunk['revenue'] = (
            chunk['quantity']
            * chunk['unit_price']
            * (1 - chunk['discount'])
        )

        chunk = chunk[chunk['revenue'] >= 100]

        # Pay attention to all logic below this line, as this is the major difference from the first implementation
        metrics = chunk.groupby(
            'department',
            as_index=False
        ).agg(
            revenue_total=('revenue', 'sum'),
            quantity_total=('quantity', 'sum'),
            transaction_count=('transaction_id', 'count')
        )

        for row in metrics.itertuples(index=False):
            department = row.department

            if department not in department_totals:
                department_totals[department] = {
                    'revenue_total': 0,
                    'quantity_total': 0,
                    'transaction_count': 0
                }

            totals = department_totals[department]

            totals['revenue_total'] += row.revenue_total
            totals['quantity_total'] += row.quantity_total
            totals['transaction_count'] += row.transaction_count

    results = pd.DataFrame(
        [
            {'department': department, **metrics}
            for department, metrics in department_totals.items()
        ],
        columns=[
            'department',
            'revenue_total',
            'quantity_total',
            'transaction_count'
        ]
    )

    results['revenue_average'] = (
        results['revenue_total']
        / results['transaction_count']
    )

    results = results.sort_values(
        by='revenue_total',
        ascending=False
    )

    results.to_parquet(output_path, index=False)

    return results

print(batch_analyze_transactions('./transactions.csv', './transactions.parquet', 4))