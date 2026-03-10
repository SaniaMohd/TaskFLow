import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://admin:admin@db:5432/tasks"

engine = None

# wait until postgres is ready
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL, pool_pre_ping=True)
        connection = engine.connect()
        connection.close()
        print("Database connected!")
        break
    except Exception:
        print("Database not ready yet, retrying...")
        time.sleep(2)

SessionLocal = sessionmaker(bind=engine)