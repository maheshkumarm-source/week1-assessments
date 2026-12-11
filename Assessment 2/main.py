import csv
import json
import requests
import os
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")


with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)


high_earners = [
    emp for emp in employees
    if int(emp["salary"]) > 50000
]

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)


with open("high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=employees[0].keys()
    )
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


users = []

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )
    response.raise_for_status()
    users = response.json()

    for user in users[:3]:
        print(
            f'{user.get("id")} - {user.get("name")} - {user.get("email")}'
        )

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")



users_data = []

for user in users:
    users_data.append({
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": user.get("address", {}).get("city")
    })


with open("users.json", "w") as file:
    json.dump(users_data, file, indent=4)



try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")
