import pandas as pd
import os

# Get the path relative to the agents directory
current_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(current_dir, "..", "data", "Laptop Orders.csv")

product_orders_df = pd.read_csv(data_path)

print(product_orders_df)
