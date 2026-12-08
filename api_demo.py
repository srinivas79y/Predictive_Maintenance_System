import json

import httpx
from prefect.settings import get_current_settings

api = get_current_settings().api
base_url = str(api.url).rstrip("/")
headers = {"Authorization": f"Bearer {api.key.get_secret_value()}"}

requests = [
    (
        "Deployment",
        "deployments/ae0c5f08-8d7b-42da-8e0c-b6ee7c7e4ff5",
        ["name", "id", "flow_id", "work_pool_name", "work_queue_name"],
    ),
    (
        "Flow",
        "flows/48cc3407-8dd2-4b61-a206-478fd810877b",
        ["id", "name"],
    ),
    (
        "Flow run",
        "flow_runs/06b1577d-978f-78c7-8000-54b040bdd3da",
        ["name", "state_type", "start_time", "end_time", "deployment_id"],
    ),
]

with httpx.Client(headers=headers, timeout=30) as client:
    for label, path, fields in requests:
        url = f"{base_url}/{path}"
        response = client.get(url)
        print(f"\n{label}\nGET {url}\nHTTP status: {response.status_code}")
        response.raise_for_status()
        data = response.json()
        print(json.dumps({field: data.get(field) for field in fields}, indent=2))