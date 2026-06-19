from fastapi import FastAPI

app = FastAPI()

@app.get("/login/")
def read_login(user_id:int ,user_name:str):
    return{


        "User_Id":user_id,
        "User_Name":user_name,
        "email":"usama@gmail.com",
        "Password":"Allah786",
        "Status":"Success"

        
    }