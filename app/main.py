from fastapi import FastAPI

from app.routers import (
    auth,
    categories,
    products,
    inventory,
    orders,
    payments,
    reviews,
    notifications,
    dashboard,
)

app = FastAPI(
    title="Inventory & Order Management System",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(inventory.router)
app.include_router(orders.router)
app.include_router(payments.router)
app.include_router(reviews.router)
app.include_router(notifications.router)
app.include_router(dashboard.router)