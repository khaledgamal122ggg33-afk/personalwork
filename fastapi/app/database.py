from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .config import settings

sqlalchemy_database_url= f"postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/fastapi"

engine = create_engine(sqlalchemy_database_url)

Sessionlocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

base = declarative_base()

def get_db():
    db = Sessionlocal()
    try :
        yield db
    finally :
        db.close 


while True :
    try:
        conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='1234',cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("database conntected ")
        break
    except Exception as error:
        print("conntiction faild")        
        print("error :",error)        
        time.sleep(2)        