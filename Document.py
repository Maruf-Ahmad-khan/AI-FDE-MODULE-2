from typing import Literal
from pydantic import BaseModel, ConfigDict

class CustomerModel(BaseModel):
     
     model_config = ConfigDict(
          
          extra = "forbid"
     )
     
     customer_name : str
     quantity : int
     
     
customer = CustomerModel(
     
     customer_name="Maruf khan",
     quantity= 2
)

print(customer)
print(customer.model_dump())
     