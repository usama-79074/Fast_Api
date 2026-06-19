from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {
        
        "Name":"Usama Ahmad",
        "Message": "Hello Welcome",
        "Status":"Success"
            
            
             }
