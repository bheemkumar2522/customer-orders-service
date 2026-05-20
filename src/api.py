from fastapi import FastAPI

app = FastAPI(title="Customer Orders Service")


@app.get("/orders")
def list_orders(customer_id: str | None = None, status: str | None = None):
    """List orders, optionally filtered by customer or status."""
    ...


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    """Retrieve a single order by its ID."""
    ...


@app.post("/orders/{order_id}/refund")
def refund_order(order_id: str, amount: float):
    """Issue a refund against an existing order."""
    ...
