from fastapi import FastAPI, Depends

app = FastAPI()

def get_user():
     
     return {
          
          "userid": 10,
          "username": "Maruf",
          "role" : "Admin",
          "department": "Data Science"
     }
     
@app.get("/")

def home(user: dict = Depends(get_user)):
     
     return {
          
          "userid" : user["userid"],
          "username": user["username"],
          "role": user["role"],
          "department": user["department"]
     }
     
     