from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {
        
        "Name":"Usama Ahmad",
        "Message": "Hello Welcome",
        "Status":"Success"
            
            
             }

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {
        "user_id": user_id,
        "Name": "Usama",
        "email": "usama@gmail.com",
        "Status": "Success"
    }





# poetry run uvicorn main:app --reload

