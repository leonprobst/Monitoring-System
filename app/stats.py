import datetime
from .db import SessionLocal, Service, Log

def get_error_stats(interval_minutes=1):
    db = SessionLocal()
    now = datetime.datetime.now(datetime.timezone.utc)
    interval_start = now - datetime.timedelta(minutes=interval_minutes)
    
    services = db.query(Service).all()
    stats = {}
    
    for service in services:
        error_count = (
            db.query(Log)
            .filter(Log.service_id == service.id)
            .filter(Log.level == "ERROR")
            .filter(Log.timestamp >= interval_start)
            .count()
        )
        stats[service.name] = {
            "errors_last_minute": error_count,
            "total_errors": service.error_count
        }
    db.close()
    return stats