import pandas as pd
import os
from langchain_core.tools import tool

# Get the path relative to the agents directory
current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "..", "data", "Laptop pricing.csv")

product_pricing_df = pd.read_csv(csv_path)
print(product_pricing_df)


@tool
def get_laptop_price(laptop_name: str) -> int:
    """
    This function returns the price of a laptop, given its name as input.
    It performs a substrings match between the input name and the laptop name.

    If a match is found, it returns the price of the laptop.
    if there is NO match found, ir return -1
    :param laptop_name:
    :return:
    """

    # Filter Dataframe for matching name
    match_records_df = product_pricing_df[
        product_pricing_df["Name"].str.contains("^" + laptop_name, case=False)
    ]

    if len(match_records_df) == 0:
        return -1
    else:
        return match_records_df["Price"].iloc[0]


# Test the tool
# print(get_laptop_price("alpha"))
# print(get_laptop_price("testing"))
