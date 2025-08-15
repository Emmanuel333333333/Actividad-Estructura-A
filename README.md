# Ejemplo FastAPI con tres entidades (User, Product, Order)

## Requisitos
- Python 3.10+ recomendado

## Instalación
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

## Ejecutar en modo desarrollo
```bash
fastapi dev src/main.py
```

Visita: http://127.0.0.1:8000/docs

## Endpoints de ejemplo
- POST /api/users/        -> {"username": "john", "email": "john@example.com"}
- POST /api/products/     -> {"name": "Laptop", "price": 999.99}
- POST /api/orders/       -> {"user_id": 1, "product_id": 1}
- GET  /api/users/1, /api/products/1, /api/orders/1

## Notas
- Base de datos SQLite (test.db). Cambia `DATABASE_URL` en `src/database.py` para PostgreSQL/MySQL, etc.
- La estructura es modular: modelos, esquemas y rutas por entidad.
- Pydantic v2: se usa `from_attributes = True` para mapear desde ORM.
