import uuid

import requests

url = "http://<internal-host>/api/v1/run/b107a791-c45a-422c-8a84-1797fdb8eaf3"

headers = {"x-api-key":os.getenv("LANGFLOW_API_KEY", "")}

def langflow_request(input:str,session_id:str="",prompt:str=""):
    json_data = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": input,
        "session_id": session_id or str(uuid.uuid4()),
    }

    if prompt:
        json_data["tweaks"]={
            "Prompt Template-Fc7U1":{
                "template":prompt,
            }
        }

    resp = requests.post(url, json=json_data, headers=headers)
    resp_data = resp.json()
    return (resp_data['session_id'],
            resp_data["outputs"][0]["outputs"][0]["outputs"]["message"]["message"])
# print(langflow_request("不要编写笑话了,我刚刚问了几个问题"))
ret = langflow_request("Python的list的常用函数?",
                       prompt="你是python专家,只回答python相关的问题,其他问题回答不知道")
print(ret)