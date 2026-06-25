
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

#for model we use base and for session we are using sessionmaker 

db_url="mysql+pymysql://root:system@localhost:3306/fastapi" 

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







































