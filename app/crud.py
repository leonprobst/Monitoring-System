import datetime
from .db import SessionLocal, Service, Log

services = {}

def add_heartbeat(service_name):
    #Adds or updates heartbeat for a service
    db = SessionLocal()
    service = db.query(Service).filter(Service.name == service_name).first()
    if not service:
        service = Service(name=service_name, last_heartbeat=datetime.datetime.now(datetime.timezone.utc), error_count=0)
        db.add(service)
    else:
        service.last_heartbeat = datetime.datetime.now(datetime.timezone.utc)
    db.commit()
    db.close()

def add_log(service_name, level, message):
    db = SessionLocal()
    service = db.query(Service).filter(Service.name == service_name).first()
    if not service:
        service = Service(name=service_name, last_heartbeat=datetime.datetime.now(datetime.timezone.utc))
        db.add(service)
        db.commit()
    log = Log(service_id=service.id, level=level, message=message)
    if level.upper() == "ERROR":
        service.error_count += 1
    db.add(log)
    db.commit()
    db.close()
def get_service_status():
    #returns status of all services based on last heartbeat and error count
    db = SessionLocal()
    result = {}
    now = datetime.datetime.now(datetime.timezone.utc)
    
    services = db.query(Service).all()
    for service in services:
        heartbeat = service.last_heartbeat
        if heartbeat is None:
            status = "DOWN"
        else:
            if heartbeat.tzinfo is None:
                heartbeat = heartbeat.replace(tzinfo=datetime.timezone.utc)
            status = "UP" if (now - heartbeat) < datetime.timedelta(seconds=30) else "DOWN"
        
        logs_query = (
            db.query(Log)
            .filter(Log.service_id == service.id)
            .order_by(Log.timestamp.desc())
            .limit(5)
            .all()
        )
        logs = [{"level": log.level, "message": log.message, "timestamp": log.timestamp.isoformat()} for log in logs_query]
        
        result[service.name] = {
            "status": status,
            "errors": service.error_count,
            "logs": logs
        }
    db.close()
    return result