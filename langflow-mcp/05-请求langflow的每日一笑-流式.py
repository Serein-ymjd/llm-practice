import json
import uuid

import requests

url = "http://<internal-host>/api/v1/run/b107a791-c45a-422c-8a84-1797fdb8eaf3?stream=true"

headers = {"x-api-key":os.getenv("LANGFLOW_API_KEY", "")}

def langflow_request(input:str,session_id:str=""):
    json_data = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": input,
        "session_id": session_id or str(uuid.uuid4()),
    }

    with requests.post(url, json=json_data, headers=headers,stream=True) as r:
        for line in r.iter_lines():
            if line:
                line_data = json.loads(line.decode("utf-8"))
                if 'chunk' in line_data['data'] and line_data['data']['chunk']:
                    print(line_data['data']['chunk'],end="",flush=True)

langflow_request("八戒和嫦娥")
