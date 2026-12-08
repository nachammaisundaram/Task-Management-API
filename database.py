from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

engine = create_engine("sqlite:///tasks.db")
Base = declarative_base()
sessionlocal = sessionmaker(bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db 
    finally:
        db.close()