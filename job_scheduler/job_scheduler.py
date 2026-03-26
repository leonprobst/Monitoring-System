from fake_services.configs import SERVICES
from app.crud import change_service_status

change_service_status("service-a", "BUSY")
change_service_status("service-b", "DOWN")
change_service_status("service-c", "FREE")
