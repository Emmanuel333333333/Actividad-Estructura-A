from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Para desarrollo usamos SQLite. Cambia la URL para PostgreSQL/MySQL si lo necesitas.
# check_same_thread=False permite usar la misma conexión en distintos hilos (típico en apps web).
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependencia de FastAPI para obtener una sesión por request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
