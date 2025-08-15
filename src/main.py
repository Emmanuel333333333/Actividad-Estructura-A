from fastapi import FastAPI
from src.database import Base, engine
from src.routers import users, products, orders

app = FastAPI(title="FastAPI with 3 Entities")

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Incluir los routers con prefijo /api
app.include_router(users.router, prefix="/api")
app.include_router(products.router, prefix="/api")
app.include_router(orders.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI with 3 entities"}
