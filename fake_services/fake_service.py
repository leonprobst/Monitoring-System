from app.crud import add_heartbeat, add_log, get_service_status

class FakeService:
    def __init__(self, service_name, heartbeat_interval, error_rate, base_url):
        self.service_name = service_name
        self.heartbeat_interval = heartbeat_interval
        self.error_rate = error_rate
        self.base_url = base_url
    
    def send_heartbeat(self):
        add_heartbeat(self.service_name)
        
    def send_log(self, level, message):
        add_log(self.service_name, level, message)
    
    def get_status(self):
        return get_service_status()