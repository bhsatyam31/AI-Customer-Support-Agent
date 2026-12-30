ORDERS = {
    "ORD101": "Shipped",
    "ORD102": "Delivered",
    "ORD103": "Processing"
}


def get_order_status(order_id):
    """Return a sample order status, or 'Order not found' for unknown IDs."""
    print("[FILE: tools/order_tool.py] get_order_status() started")
    print("[ORDER STATUS] Searching the sample order list")

    status = ORDERS.get(order_id, "Order not found")

    print("[ORDER STATUS] Lookup completed")
    return status