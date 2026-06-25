
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os 
#for model we use base and for session we are using sessionmaker 

db_url= os.getenv("DATABASE_URL")

engine=create_engine(db_url)

sessionData=sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine    
)

base=declarative_base()  #here entities will be created using base 


#here session will be created and will be closed 
def get_data():
    data=sessionData()
    try:
        yield data
    finally:
        data.close() 

    return data







































