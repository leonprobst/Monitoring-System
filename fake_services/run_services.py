import time
from threading import Thread
from configs import SERVICES
from fake_service import FakeService
import os

threads = []

def main():
    base_url = os.getenv("BASE_URL", "http://api:8000")
    for config in SERVICES:
        service = FakeService(
            config["name"],
            config["heartbeat_interval"],
            config["error_rate"],
            config["status"],
            base_url,
        )
        print(f"Starting {service.service_name}...")
        thread = Thread(target=service.run, name=service.service_name)
        thread.start()
        threads.append(thread)
        time.sleep(0.2)
        statuses = service.get_status() or {}
        print({service.service_name: statuses.get(service.service_name)})

if __name__ == "__main__":
    main()