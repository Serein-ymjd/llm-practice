import uuid
import requests

url = "http://<internal-host>/api/v1/run/aae78cd8-f6cd-4835-9c4f-2a1f95ede026"
headers = {"x-api-key": os.getenv("LANGFLOW_API_KEY", "")}


def langflow_request(thread_id: str="",resume_value="" ,session_id: str = ""):
    json_data = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": "",
        "session_id": session_id or str(uuid.uuid4()),
        "tweaks":{
            "DynamicCreateData-BslUF": {
                "dynamic_resume_value": resume_value,
                "dynamic_thread_id": thread_id,
            }

        }
    }

    resp = requests.post(url, json=json_data, headers=headers, timeout=60)
    resp_data = resp.json()
    return (
        resp_data["session_id"],
        resp_data["outputs"][0]["outputs"][0]["outputs"]["message"]["message"],
    )

# print(langflow_request())
print(langflow_request("00e6d1d26b044396ae9185b7a14cd5dc",resume_value="yes"))

# if __name__ == "__main__":
#     session_id, answer = langflow_request("宫保鸡丁需要哪些食材？")
#     print("session_id:", session_id)
#     print("answer:", answer)