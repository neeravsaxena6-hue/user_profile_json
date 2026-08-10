from fastapi import FastAPI, HTTPException
import json
from pydantic import BaseModel,Field
from typing import Optional
app=FastAPI()

@app.get("/")
async def root():
    return {
        "message": "Welcome to the User Profile API"
    }

@app.get("/users")
async def get_user():
    with open("DB.json","r") as f:
      users=json.load(f)
    return users

@app.get("/users/{id}")
async def get_all(id:int):
     with open("DB.json","r") as f:
         users=json.load(f)
         for user in users:
            if user["id"] == id:
                return user

class  User(BaseModel):
    id:int=Field(description="enter user Id ")
    name:str=Field(description="enter the name ")
    age:int=Field(description="enter your age")
    city:str=Field(description="enter your city ")
class UserResponse(BaseModel):
    message: str
    user: User
@app.post("/users",response_model=UserResponse)
async def create_user(user: User):
    with open("DB.json", "r") as f:
        users = json.load(f)

    users.append(user.model_dump())

    with open("DB.json","w") as f:
        json.dump(users,f,indent=4)

    return {"message":" the user is successfully created ",
   "user": user}    

@app.delete("/users/{id}")
async def remove_user(id:int):
    with open("DB.json","r") as f:
        users=json.load(f)
        for user in users:
            if user["id"]==id:
                users.remove(user)
                with open("DB.json","w") as f:
                    json.dump(users,f,indent=4)
                return {"message":"deleted "}   
        raise HTTPException(
          status_code=404,
           detail="user not found"
          )                                             

@app.put("/users/{id}",response_model=UserResponse)
async def update_user(id:int ,user:User):
    with open("DB.json","r") as f:
        users=json.load(f)
        for index, existing_user in  enumerate(users):    
            if existing_user["id"]==id:
                users[index]=user.model_dump()
                
                with open("DB.json","w") as f:
                    json.dump(users,f,indent=4)
                    
                return {
                    "message":"the user updated",
                    "user": user
                }
    raise HTTPException(
    status_code=404,
    detail="User not found"
                      )

class Update_users(BaseModel):
      name:Optional[str]=None
      age:Optional[int]=None
      city:Optional[str]=None

@app.patch("/users/{id}",response_model=UserResponse)
async def patch_users(id:int,user:Update_users):
    with open("DB.json","r") as f:
        users=json.load(f)
        for existing_user in users:
            if existing_user["id"]==id:
                updates=user.model_dump(exclude_unset=True)
                existing_user.update(updates)
                with open("DB.json", "w") as f:
                     json.dump(users, f, indent=4)
                return {
                          "message": "User updated successfully",
                              "user": existing_user
                            }
    raise HTTPException(
        status_code=404,
        detail="User not found"
                          )
        
                