# we can use the localhost if we want the ip address on the same machine
# in our machine we can run multipe services or server services but how can we differentiate this services 
## and that's where we can use the port number - eg fastAPI is running on port 8000, React running on port 3000

#uvicorn is the ASGI server used to run(serve) FastAPI applications
from fastapi import FastAPI, HTTPException
app = FastAPI()
def greet():
    return "welcome to the world" # I want to return this on the home page
## here we have to return the message in order to get that message onto our website and not do print
## so the show this message on the webpage, we have to run the server i.e. uvicorn

# from two problems i.e. 1. we didn't print the message to the webstie and 2. we didnt run our server
## we overcome our one problem i.e. we ran our server i.e. uvicorn

# so to deal with the first problem i.e. showing the message on the website, we need to learn the REST api
# REST API: stands for Representational State Transfer
## whenever the client(frontend) sends the request(data) to the server(backend) then the server Response(Current State or Current Data) 
# We need to send the state in the representational format and we are transfering it and that's why the term is Representational State Transfer

## so in order for a client to reach to the server -- we need to build the endpoints
## eg /api/explore, /api/payments, /api/buy
## to build such endpoints, we need to use the APIs
## in order to access the server, we have to access the server's APIs -> If i am a server and if i want the client have to  access me -> I have to BUILDthose APIs
## so we need to build the api to connect the browser(localhost) and the server

### if i want the client to get the data from server then client has to request and the server has to accept it  
### now the question arrise, how will the server accept it -> Using CRUD Operations -> for this operations we have amazing protocol for web applications i.e. HTTP 
#### Get: Read, Post: Create, Put: Update, Delete: Delete there are mostly used operations


@app.get("/")  # here we are using the Decorators, app is the instance of FastAPI and it has the method called get
## here in order to trying to access the home page, we need to write / within the get method 
def greet():
    return "Hello, Welcome to the world"


# when we want to fetch the data, we use the Get method with the same URI
# when we want to create the data, we use the Post method with the same URI
# when we want to update the data, we use the Put method with the same URI
# when we want to delete the data, we use the Delete method with the same URI
# so we can use the same URI for all the operations but we have to use different methods for different operations 

from models import Product
### creating the objects of the class Product
products = [
     Product(id = 1, name = "Laptop", description = "Lenovo", price = 50000.0, quantity = 25), # here we created a constructor of the class Product
     Product(id = 2, name = "Mobile", description = "Samsung", price = 20000.0, quantity=55),
     Product(id = 3, name = "TV", description = "LG", price = 50000,quantity = 60),
     Product(id = 4, name = "Remote", description = "AC Remote",price = 70000,quantity= 90),
     Product(id = 5, name = "AC", description = "Voltas", price = 30000, quantity = 45)
]

from database import session, engine
import database_models

def init_db():
    db = session()
    # I dont want this function to run every time when i start the server.
    count = db.query(database_models.Product).count
    if count == 0:
        for product in products: # get the product from the list and add it to the database
            db.add(database_models.Product(**product.model_dump())) # model_dump is the method of the pydantic model which will return the data in the form of dictionary and then we can pass that data to the database model and then we can add that data to the database
        ## here we are doing ** means we are unpacking the dictionary and passing the values to the database model -- so that we can get the data in key value pair 


        db.commit() # here we are commiting the data to the database, so that it will be saved in the database
        db.close() # here we are closing the connection with the database

init_db() # here we are calling the init_db function to save the data in the database, so that we can get the data from the database when we fetch the data from the database


@app.get("/products")
def get_all_product():
    # db connection
    # db = session()
    # db.query() # here we can write a query, but not the sql query, here we are using sqlalchemy so here we are just using the orm feature of sqlalchemy -> I just have to work with the python objects and it should create the query for me
    ### if i say - save -> it should create incert query and if i say - fetch -> It should create select query
    ## once we are connected then we have to fire some queries

    return products #ohh nice its working, but there is one problem in it -> instead of returning the products i want to connect the database

# here we need to some more things, like price, qty should not be -ve, description must have more than 10 characters or atleast two words
# so here we need to perform the data validation
## here we take the help of pydantic for data validation  


## now fetching only one product, but i want to accept the id of the product and after the product will show on swagger ui
@app.get("/product/{id}")
def get_product_by_id(id: int): # here we should except the id of the product
    for prod in products:
        if id == prod.id:
            return prod
    # return "product not found"
    raise HTTPException(status_code=404, detail = f"Product having {id} id is not found")



# Now I want to add the record means I want to add the product in the list
@app.post("/product")
def add_product(product: Product): # we will get the data in the format/type of class Product itself
    products.append(product)
    return product



# now I want to update (put) the product, means I want to kind of update the details of the product
## I want to update the product from the product list with for a particular product means I have to deal with the id of the product 
### for that I have to iterate to that product id and make the changes to that particular product 
### If i want to update the particular field of the product in that case we can use the patch 
@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)): # it will iterate to the second last product 
        if products[i].id == id: # if the product id match with the particular product that we have to make changes in 
            products[i] = product  # replace that product which you got from the client
            return "Product updated successfully"

    #return "Product not found"
    raise HTTPException(status_code=404, detail = f"Product having {id} id is not found")


@app.delete("/product") # deleting the product by id, but i want to show that which product has reomved also
def delete_prodcut_by_id(id: int, product: Product):
    for i in range(len(products)): # iteration to that id
        if products[i].id == id:
            del(products[i])
            return f"The product {product} has removed successfully"
        
    raise HTTPException(status_code=404, detail=f"The product not fount at {id}th id")



## now its time to integrating the PostgreSQL database to fastapi
## the recommended way to integrate the database is using the SQLAlchemy library if we are using fastAPI, SQL Al
## we have to install the psycopg2 library to connect the PostgreSQL database to fastapi
## why sql alchemy -> it provide ORM i.e. object relational mapping,  

### ORM (Object Relational Mapping) is a technique that allows developers to interact with a database using object-oriented programming instead of writing raw SQL queries. Libraries like SQLAlchemy provide ORM support by mapping classes to tables and objects to records in the database.
## so here we need two things: 1. SQLAlchemy and 2. a driver to postgreSQL since here we are using the PostgreSQL (pip install sqlalchemy psycopg2) 
# ((or) for my sql -> we have "my sql connector for python")

# if we are using the mysql we need to change just two things 1. the driveer and 2. the connection string or the linen of code to connection, rest of the things will be same for both the databases

## now its time to start the configuration


## import the database models
import database_models
database_models.Base.metadata.create_all(bind = engine)  # here we can get the metadata for that particular class like column name, table name, data type and based on that we create_all
## which ever class that inheriting the Base, just create a table and bind = engine, so that it will create the table in the database and also it will create the connection with the database


## now I want to save the data in the database
# and i want to do that only once, so whenever i open the application, it will check that if the data is already ther in the database then it will not save the data again, but if the data is not there in the databsae then it will save the data in the database

### doing this because when we save the same data two time, the error will occur because of the primary key constraint, so we have to avoid that error by checking that if the data is already there in the database then we will not save the data again, but if the data is not there in the database then we will save the data in the database


### CORS error: Cross Origin Resource Sharing error, this error occurs when we are trying to access the server from a different origin, 
## for example: if we are trying to access the server from the localhost:3000 and the server is running on localhost:8000 then we will get the CORS error, because the origin is different, 
## by default, the CORS is always disabled in the fastAPI, so when we are trying to access the server from a different origin then we will get the CORS error, because the CORS is disabled by default in the fastAPI,
# so to avoid this error we have to enable CORS in our fastAPI application.

## so if the frontend and backend are running on different ports then we will get the CORS error if the CORS is not properly configured on the backend, so to avoid this error we have to enable CORS in our fastAPI application, so that we can access the server from a different origin without getting the CORS error.

