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
        thread = Thread(target=service.run)
        thread.start()
        threads.append(thread)
        print(service.get_status())

if __name__ == "__main__":
    main()