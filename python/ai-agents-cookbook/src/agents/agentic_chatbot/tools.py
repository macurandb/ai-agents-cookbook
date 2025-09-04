from langchain_core.tools import tool

from agents.agentic_chatbot.df_data import product_orders_df


@tool
def get_orders_details(order_id: str) -> str:
    """
    This function returns details about a laptop order, given an order ID
    It performs an exact match between the input order id and available order ids
    If a match is found, it returns products(laptops) ordered, quantity ordered and delivery
    date.
    If there is NO math found, it returns -1
    """

    match_order_df = product_orders_df[product_orders_df["Order ID"] == order_id]
    if len(match_order_df) == 0:
        return -1
    else:
        return match_order_df.iloc[0]["Order ID"]


@tool
def update_quantity(order_id: str, new_quantity: int) -> bool:
    """
    This function returns details about a laptop order, given an order ID
    It performs an exact match between the input order id and available order ids
    If a match is found, it returns products(laptops) ordered, quantity ordered and delivery
    date.
    If there is NO math found, it returns -1
    """

    match_order_df = product_orders_df[product_orders_df["Order ID"] == order_id]
    if len(match_order_df) == 0:
        return -1
    else:
        product_orders_df.loc[
            product_orders_df["Order ID"] == order_id, "Quantity Ordered"
        ] = new_quantity
        return True


# Test the tool. Before running the test, comment @tool annotation

# print(get_orders_details("ORD-6948"))
# print(update_orders("ORD-6948", 10))
# print(get_orders_details("ORD-6948"))
# print(product_orders_df)
