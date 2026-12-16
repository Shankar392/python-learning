
import csv
import json
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("API_KEY")

# 1. Read employees.csv and create JSON and high earners CSV
with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

high_earners = [
    emp for emp in employees
    if float(emp["salary"]) > 50000
]

with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)

print("Rows read:", len(employees))
print("High earners:", len(high_earners))

# 2. Get first 3 users from API
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )
    response.raise_for_status()
    users = response.json()

    for user in users[:3]:
        print(user["id"], "-", user["name"], "-", user["email"])

    # 3. Extract nested JSON field using get()
    selected_users = [
        {
            "id": user.get("id"),
            "name": user.get("name"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }
        for user in users
    ]

    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(selected_users, file, indent=4)

except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

# 4. Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )
    response.raise_for_status()
except requests.exceptions.HTTPError:
    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print("HTTP error:", response.status_code)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")