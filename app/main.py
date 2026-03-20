from fastapi import FastAPI, HTTPException
try:
    from .crud import add_heartbeat, add_log, get_service_status
except ImportError:
    from crud import add_heartbeat, add_log, get_service_status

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

@app.post("/log")
def log(payload: dict):
    """
    Gets log from services
    payload = {
        "service_name": "service-a",
        "level": "error",
        "message": "An error occurred"
    }
    """
    
    service_name = payload.get("service_name")
    level = payload.get("level")
    message = payload.get("message")
    
    if not service_name or not level or not message:
        raise HTTPException(status_code=400, detail="service_name, level and message are required")
    add_log(service_name, level, message)
    return {"status": "log received"}

@app.get("/services")
def services():
    return get_service_status()