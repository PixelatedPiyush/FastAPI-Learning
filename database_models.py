## this file is for database models, that is sql alchemy models, here we have to create the class for sql alchemy to use, and this class will be used to create the table in the database and also to perform the crud operations on the database
## creating a class for sql alchemy to use
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base 
Base = declarative_base() # making the object of the module called declarative_base

class Product(Base): # because of this Base, the sqlalchemy will know that the class Product is linked with the database -> here Base is used for the inheritance

    __tablename__ = "products" # adding a table name that is sqlalchemy will use for storing the data, here we can give any name to the table, but it is good practice to give the same name as the class name but in lowercase and plural form

    id = Column(Integer, primary_key = True, index = True, ) # here we need to specify the values like is it integer, float, string, or is it a primery key or not, do we want the indexing or not
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
# insted of specifying the type using(:), we have to assign the type using (=)
# now this class is ready to map with the table 

## this should reflect in my database