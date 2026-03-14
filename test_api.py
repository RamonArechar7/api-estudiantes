import requests

BASE_URL = "http://127.0.0.1:5000"

def test_api():
    print("--- Testing POST /estudiantes ---")
    payload = {
        "nombre": "Juan Pérez",
        "carrera": "Sistemas",
        "semestre": 5
    }
    response = requests.post(f"{BASE_URL}/estudiantes", json=payload)
    print(f"POST Status: {response.status_code}")
    student_id = response.json()['estudiante']['id']
    print(f"Created Student ID: {student_id}")

    print("\n--- Testing GET /estudiantes (All) ---")
    response = requests.get(f"{BASE_URL}/estudiantes")
    print(f"GET All Status: {response.status_code}")
    print(f"Body: {response.json()}")

    print(f"\n--- Testing GET /estudiantes/{student_id} (Single) ---")
    response = requests.get(f"{BASE_URL}/estudiantes/{student_id}")
    print(f"GET Single Status: {response.status_code}")
    print(f"Body: {response.json()}")

    print(f"\n--- Testing PUT /estudiantes/{student_id} (Update) ---")
    update_payload = {"semestre": 6}
    response = requests.put(f"{BASE_URL}/estudiantes/{student_id}", json=update_payload)
    print(f"PUT Status: {response.status_code}")
    print(f"Updated Body: {response.json()}")

    print(f"\n--- Testing DELETE /estudiantes/{student_id} (Delete) ---")
    response = requests.delete(f"{BASE_URL}/estudiantes/{student_id}")
    print(f"DELETE Status: {response.status_code}")
    print(f"Body: {response.json()}")

    print("\n--- Testing GET /estudiantes (should be empty if we only had one) ---")
    response = requests.get(f"{BASE_URL}/estudiantes")
    print(f"GET All Status: {response.status_code}")
    print(f"Body: {response.json()}")

if __name__ == "__main__":
    test_api()
