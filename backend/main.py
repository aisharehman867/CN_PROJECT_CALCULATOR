import os
import socket 
from fastapi import FastAPI,Request,HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError 
from starlette.exceptions import HTTPException as StarletteHTTPException
from pydantic import BaseModel,Field
from dotenv import load_dotenv
from sqlalchemy import create_engine,text
from backend.routes import auth, calculations
load_dotenv()
app=FastAPI()
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(calculations.router, prefix="/api/v1/calculations", tags=["Calculations"])
DATABASE_URL=os.getenv("DATABASE_URL")
SERVER_IP=os.getenv("SERVER_IP")
engine=None
if DATABASE_URL:
    engine=create_engine(DATABASE_URL)
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request,exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status":"error",
            "message":str(exc.detail),
            "data":None
        }
    )
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request:Request,exc:RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "status":"error",
            "message":"Validation failed",
            "data":exc.errors()
        }
    )
@app.exception_handler(Exception)
async def general_exception_handler(request: Request,exc:Exception):
    return JSONResponse(
        status_code=500,
        content={
            "status":"error",
            "message":"Internal server error",
            "data":None
        }
    )

class ValidationRequest(BaseModel):
    name:str=Field(min_length=3,max_length=50)
    age:int=Field(ge=18,le=100)

@app.get("/api/v1/health") 
def health_check():
    db_status=False
    try:
        if engine:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
                db_status=True
    except Exception:
        db_status=False
    return {
        "status":"success",
        "message":"Health check completed",
        "data":{
        "hostname":socket.gethostname(),
        "ip":SERVER_IP,
        "database_reachable":db_status
        }
    }      

@app.get("/api/v1/whoami")
def whoami(request:Request):
    client_ip=request.client.host
    if client_ip=="127.0.0.1" or client_ip==SERVER_IP:
        connection_type="LOCAL"
    else:
        connection_type="REMOTE"
    return{
        "status":"success",
        "message":"client information retrieved",
        "data":
        {
        "client_ip":client_ip,
        "server_ip":SERVER_IP,
        "connection":connection_type
    }     
    }
@app.post("/api/v1/validation-check",status_code=201)
def validation_check(user: ValidationRequest):
    return {
        "status":"success",
        "message":"Validation successful",
        "data":{
            "name":user.name,
            "age":user.age
        }
    }
