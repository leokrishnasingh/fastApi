

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Replace user, password, host, port, and db_name with your actual MySQL credentials
# DATABASE_URL = "mysql+pymysql://fastapiuser:StrongPassword123!@localhost:3306/your_database_name"


url_object = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Password!@localhost!",  # Put your raw password here as-is
    host="localhost",
    port=3306,
    database="your_database_name",
)

engine = create_engine(url_object, echo=True)
LocalSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
