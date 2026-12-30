
import json
from src.reporter import generate_report

from src.checker import check_api
from src.database import initialize_database, save_result


initialize_database()

with open("config/endpoints.json", "r") as file:
    endpoints = json.load(file)


for endpoint in endpoints:

    result = check_api(
        endpoint["name"],
        endpoint["url"]
    )

    save_result(result)

    print("-------------------------")
    print("API:", result.name)
    print("Status:", result.status_code)
    print("Response Time:", result.response_time, "seconds")
    print("Success:", result.success)

    if result.error:
        print("Error:", result.error)
generate_report()
print("-------------------------")
print("All results saved to database.")
