import requests

BASE_URL = "http://127.0.0.1:8001/api/"
USERNAME = "test"
PASSWORD = "1234"

# Get List
response = requests.get(BASE_URL + "films/", auth=(USERNAME, PASSWORD))
print("GET List:", response.status_code)
print(response.json())

# Get item by ID
response = requests.get(BASE_URL + "films/1/", auth=(USERNAME, PASSWORD))
print("GET by ID:", response.json())

# Create item
data = {
    "title": "Мій Фільм",
    "duration": 120,
    "rating": 8.5,
    "release_date": "2025-11-10",
    "description": "Тестовий фільм",
}
response = requests.post(BASE_URL + "films/", json=data, auth=(USERNAME, PASSWORD))
print("POST:", response.status_code)
print(response.json())

# Update item by ID
update_data = {
    "title": "Мій Фільм 2",
    "duration": 120,
    "rating": 8.5,
    "release_date": "2025-11-10",
    "description": "Оновлений опис",
}
response = requests.put(BASE_URL + "films/3/", json=update_data, auth=(USERNAME, PASSWORD))
print("PUT:", response.json())

# Delete item by ID
response = requests.delete(BASE_URL + "films/1/", auth=(USERNAME, PASSWORD))
print("DELETE:", response.status_code)
