from fastapi import FastAPI, HTTPException
from crud import add_heartbeat

app = FastAPI()

@app.get("/")
def read_root():
    return {"message:" "Hello World"}

@app.post("/heartbeat")
def heartbeat(payload: dict):
    """
    Gets heartbeat from services
    payload = {"service_name": "service-a"}
    """
    
    service_name = payload.get("service_name")
    
    if not service_name:
        raise HTTPException(status_code=400, detail="service_name missing")
    
    add_heartbeat(service_name)
    
    return {"status": "ok"}
