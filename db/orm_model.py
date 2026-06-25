
from db.db_setup import base
from sqlalchemy import Integer,Column,String

class User(base):

    #base.metadata.create_all(bind=engine) create new table if not exists 
    #base.metadata.drop_all(bind=engine) drops all tables in the database

    __tablename__="user"

    id=Column(Integer,primary_key=True)
    name=Column(String(50),nullable=False,index=True)
    email=Column(String(100),nullable=False,unique=True,index=True)
    age=Column(Integer)
    password=Column(String(100),nullable=False)








































