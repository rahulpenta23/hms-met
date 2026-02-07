import os 
from dotenv import load_dotenv 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

#create engine
engine =create_engine(DATABASE_URL, echa=True)

ssessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)