import datetime
from sqlalchemy import func
from db import SessionLocal, Service, Log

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
    normalized_level = level.upper()
    if not service:
        service = Service(name=service_name, last_heartbeat=datetime.datetime.now(datetime.timezone.utc))
        db.add(service)
        db.commit()
    log = Log(service_id=service.id, level=normalized_level, message=message)
    if normalized_level == "ERROR":
        service.error_count += 1
    db.add(log)
    db.commit()
    db.close()

def get_service_status():
    #returns status of all services based on last heartbeat and error count
    db = SessionLocal()
    result = {}
    now = datetime.datetime.now(datetime.timezone.utc)
    interval_start = now - datetime.timedelta(minutes=1)
    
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
        
        error_count_interval = (
            db.query(Log)
            .filter(Log.service_id == service.id)
            .filter(func.upper(Log.level) == "ERROR")
            .filter(Log.timestamp >= interval_start)
            .count()
        )
        
        total_logs_interval = (
            db.query(Log)
            .filter(Log.service_id == service.id)
            .filter(Log.timestamp >= interval_start)
            .count()
        )
        error_rate = (error_count_interval / total_logs_interval * 100) if total_logs_interval > 0 else 0
        
        result[service.name] = {
            "status": status,
            "errors": service.error_count,
            "error_last_minute": error_count_interval,
            "error_rate_percent": round(error_rate, 2),
            "logs": logs,
            "state": service.status
        }
    db.close()
    return result

def change_service_status(service_name, new_status):
    db = SessionLocal()
    service = db.query(Service).filter(Service.name == service_name).first()
    if service:
        service.status = new_status
        db.commit()
    db.close()