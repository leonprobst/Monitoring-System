import time
from threading import Thread
from fake_services.configs import SERVICES
from fake_services.fake_service import FakeService

threads = []

def main():
    for config in SERVICES:
        service = FakeService(
            config["name"],
            config["heartbeat_interval"],
            config["error_rate"],
            "http://localhost:8000",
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