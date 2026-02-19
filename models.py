# this file is for pydantic 
# models can hold data or used to represent the data -> eg I want to represent the user of the system, then that is one model, called user model
## model have a name and it have some properties

# now I want validate the data that is coming from the client, so that we can make sure that the data is in the correct format and it is not having any invalid data
from pydantic import BaseModel

class Product(BaseModel): # here we have to inherit the BaseMOdel
    id: int
    name: str
    description: str
    price: float
    quantity: int

# the product model have these many properties.
## we represents the data in this format


# making the __init__ function for making constructor in other file or folder

    # def __init__(self, id: int, name: str, description: str, price: float, quantity: int): # now We don't need to create this constructor because we are using the BaseModel 
    #     self.id = id
    #     self.name = name
    #     self.description = description
    #     self.price = price
    #     self.quantity = quantity