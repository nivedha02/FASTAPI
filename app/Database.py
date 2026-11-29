from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2

#We need to pass db connection as URL to sqlalchemy create_engine function. The URL should be in the format of postgresql://username:password@ip-address/hostname/dbname
#SQLALCHEMY_DATABASE_URL='postgresql://username:password@ip-address/hostname/dbname'
#SQLALCHEMY_DATABASE_URL="postgresql://postgres:12345678@localhost/localhost"
SQLALCHEMY_DATABASE_URL ="postgresql+psycopg2://postgres:12345678@localhost:5432/postgres"

#Then we need to create an engine using the create_engine function from sqlalchemy. The engine is used to connect to the database and execute queries. We also need to create a sessionmaker which is used to create a session for interacting with the database. We also need to create a Base class which is used to define the models for the database tables.
engine =  create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()