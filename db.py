from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:postgres123@localhost:6969/fastapilearning"

engine = create_engine(db_url)
Session = sessionmaker(autoflush=False, autocommit=False, bind=engine)

