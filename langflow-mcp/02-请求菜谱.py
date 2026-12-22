import uuid
import requests

url = "http://<internal-host>/api/v1/run/b107a791-c45a-422c-8a84-1797fdb8eaf3"
headers = {"x-api-key": os.getenv("LANGFLOW_API_KEY", "")}


def langflow_request(input: str, session_id: str = ""):
    json_data = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": input,
        "session_id": session_id or str(uuid.uuid4()),
    }

    resp = requests.post(url, json=json_data, headers=headers, timeout=60)
    resp_data = resp.json()
    return (
        resp_data["session_id"],
        resp_data["outputs"][0]["outputs"][0]["outputs"]["message"]["message"],
    )


if __name__ == "__main__":
    session_id, answer = langflow_request("宫保鸡丁需要哪些食材？")
    print("session_id:", session_id)
    print("answer:", answer)