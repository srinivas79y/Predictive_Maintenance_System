import json

import httpx
from prefect.settings import get_current_settings

api = get_current_settings().api
base_url = str(api.url).rstrip("/")
headers = {"Authorization": f"Bearer {api.key.get_secret_value()}"}

requests = [
    (
        "Deployment",
        "deployments/fd2d4480-0c64-4050-8988-fa33928604c1",
        ["name", "id", "flow_id", "work_pool_name", "work_queue_name"],
    ),
    (
        "Flow",
        "flows/252a2b94-b978-4032-9a0c-3a0f59ea9886",
        ["id", "name"],
    ),
    (
        "Flow run",
        "flow_runs/06b11548-a8ef-7e03-8000-238b9fea7c03",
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