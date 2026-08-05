import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google.oauth2 import id_token
from google.auth.transport import requests

load_dotenv()

app = FastAPI()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
users_db = {}

@app.get("/", response_class=FileResponse)
def read_index():
    return FileResponse("index.html")

@app.get("/config")
def get_config():
    return {"google_client_id": GOOGLE_CLIENT_ID}

class GoogleTokenSchema(BaseModel):
    token: str

@app.post("/auth/google")
def google_auth(data: GoogleTokenSchema):
    try:
        id_info = id_token.verify_oauth2_token(
            data.token, 
            requests.Request(), 
            GOOGLE_CLIENT_ID
        )

        user_email = id_info.get("email")
        user_name = id_info.get("name")
        picture = id_info.get("picture")

        if user_email not in users_db:
            users_db[user_email] = {
                "email": user_email,
                "name": user_name,
                "picture": picture,
                "role": "user"
            }
            message = "User registered successfully via Google"
        else:
            message = "User logged in successfully"

        return {
            "status": "success",
            "message": message,
            "user": users_db[user_email]
        }

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Google token"
        )