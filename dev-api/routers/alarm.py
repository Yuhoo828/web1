from flask import Blueprint

api = Blueprint("alarm", __name__, url_prefix="/alarm")

entries = [
    {
        "id": "WARN1298743",
        "name": "测试策略1",
        "tempThreshold": -6.1,
        "errorMargin": 3,
        "devices": ["HT01", "HT02", "HT03"],
        "desc": "",
        "createBy": "超级管理员",
        "createTime": "2025-10-29 13:20:33",
    },
    {
        "id": "WARN1291233",
        "name": "测试策略2",
        "tempThreshold": -5,
        "errorMargin": 5,
        "devices": ["DEVIC112", "EHT01", "HT02", "HT03"],
        "desc": "",
        "createBy": "巡检员1",
        "createTime": "2025-10-21 13:20:33",
    },
]


@api.get("/list")
def list():
    return {"rows": entries}


@api.get("/<id>")
def get(id):
    for i in entries:
        if i["id"] == id:
            return {"data": i}
