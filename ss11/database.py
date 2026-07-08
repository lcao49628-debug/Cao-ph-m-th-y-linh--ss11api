from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Thông tin kết nối MySQL
DATABASE_URL = "mysql+pymysql://root:123456@localhost/parking_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Dependency tạo kết nối database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()