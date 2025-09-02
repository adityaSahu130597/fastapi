from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings


# SQL Server connection string
SQLALCHEMY_DATABASE_URL = (
    "mssql+pyodbc://sa:1281@DESKTOP-LO9IJNA\\SQLEXPRESS/fastapi"
    "?driver=ODBC Driver 17 for SQL Server"
)


# Force SQLAlchemy to use the correct SQL Server engine
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True, future=True)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

# Dependency for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# while True:
#     try:
#         # Connect to SQL Server
#         with pyodbc.connect(
#             "Driver={ODBC Driver 17 for SQL Server};"
#             "Server=DESKTOP-LO9IJNA\\SQLEXPRESS;"
#             "Database=fastapi;"
#             "UID=sa;"
#             "PWD=1281;"
#             "Trusted_Connection=no;"
#         ) as conn:
#             with conn.cursor() as cursor:
#                 # Execute query
#                 cursor.execute("""
#                     SELECT id, Singer, Song, Published, CAST(created_at AS datetime) AS created_at 
#                     FROM posts;
#                 """)
                
#                 # Fetch and print results
#                 for row in cursor.fetchall():
#                     print(row)
                
#                 # Exit the loop if successful
#                 break
#     except Exception as error:
#         print("Connecting to database failed:", error)
#         time.sleep(2)  # Wait before retrying        


  