from pydantic import BaseModel, Field 
from typing import List, Dict, Optional, Annotated

class User(BaseModel):
    id: int
    name: Annotated[str,Field(max_length=50, description="User's full name")]
    age: int = Field(gt=0, le=120)
    weight: Optional[float] = Field(default=None, description="Weight in kilograms", ge=0)
    fav_food: List[str]
    contact: Optional[Dict[str,str]] = None

def store_user(user: User):
    print(f"Storing user: {user}")

user_info = {"id": 1,
             "name": "Alice", 
             "age": 30, 
             "weight": 70.5,
             "fav_food": ["pizza", "ice cream"], 
             "contact": {"email": "alice@example.com", "phone": "123-456-7890"}
             }

user_alice = User(**user_info)

store_user(user_alice)