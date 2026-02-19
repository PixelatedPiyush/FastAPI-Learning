## this is where we have to do the configureation of the databse with the project
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:password@localhost:5432/piyush"
engine = create_engine(db_url) # now doing this we are able to connect the database
session = sessionmaker(autocommit = False, autoflush=False, bind = engine) # here we can give any name it is just a varible  
# we have to use the SessionLocal to access the database, every time you connect to something it is session
## if we connect to server that is one session, if we conncect to the database that is another session

### it will take some parameters in it = 1. autocommit = false, 2. autoflush=False, bind = engine
## here bind = flust : it is help us to database connncetion

## in create_engine() : here we have to pass the some parameters that are: 1. database type, 2. username, 3. password, 4. host, 5. port, 6. database name
## the format of the create_engine() is like this : create_engine("database_type://username:password@host:port/database_name")
## for example : create_engine("postgresql://postgres:root@localhost:5432/fastapi_db") : here we are using postgresql database
## for example : create_engine("mysql://root:root@localhost:3306/fastapi_db") : here we are using mysql database
## for example : create_engine("sqlite:///./fastapi_db.db") : here we are using sqlite database