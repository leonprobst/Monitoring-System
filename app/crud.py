import time

services = {}

def add_heartbeat(service_name):
    #Adds or updates heartbeat for a service
    if service_name not in services:
        services[service_name] = {"last_heartbeat": time.time(), "errors": 0}
    else:
        services[service_name]["last_heartbeat"] = time.time()
    return services[service_name]

def add_log(service_name, level, message):
    #saves log and counts errors for a service
    if service_name not in services:
        services[service_name] = {"last_hearbeat": time.time(), "errors": 0}
    
    if level.upper() == "ERROR":
        services[service_name]["errors"] += 1
    
    services[service_name].setdefault("logs", []).append({"level": level, "message": message, "timestamp": time.time()})
    return services[service_name]

def get_service_status():
    #returns status of all services based on last heartbeat and error count
    now = time.time()
    result = {}
    for name, data in services.items():
        status = "UP" if now -data["last_heartbeat"] < 30 else "DOWN"
        result[name] = {"status": status, "errors": data["errors"], "logs": data.get("logs", [])[-5:]}
    return result