import requests, time, random

class FakeService:
    def __init__(self, service_name, heartbeat_interval, error_rate, status, base_url):
        self.service_name = service_name
        self.heartbeat_interval = heartbeat_interval
        self.error_rate = error_rate
        self.status = status
        self.base_url = base_url
    
    def send_heartbeat(self):
        try:
            requests.post(f"{self.base_url}/heartbeat", json={"service_name": self.service_name})
        except requests.RequestException as e:
            print(f"Error sending heartbeat for {self.service_name}: {e}")

    def send_log(self, level, message):
        try:
            requests.post(f"{self.base_url}/log", json={"service_name": self.service_name, "level": level, "message": message})
        except requests.RequestException as e:
            print(f"Error sending log for {self.service_name}: {e}")

    def get_status(self):
        try:
            response = requests.get(f"{self.base_url}/services", timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error getting status for {self.service_name}: {e}")
            return None
            
    def run(self):
        while True:
            self.send_heartbeat()
            if random.random() < self.error_rate:
                self.send_log("ERROR", f"{self.service_name} simulated error.")
            else:
                self.send_log("INFO", f"{self.service_name} is running normally.")
            time.sleep(self.heartbeat_interval)