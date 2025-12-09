from flask import Blueprint

api = Blueprint("fault", __name__, url_prefix="/fault")

entries = [
    {
        "id": "FAULT1239909",
        "type": "硬件",
        "deviceId": "DEVICE1233",
        "deviceName": "测试测温机器人1",
        "location": "F1-02-03",
        "msg": "",
        "createTime": "2025-11-05 12:23:33",
        "resolveState": "误报",
        "remark": "",
    },
    {
        "id": "FAULT1239910",
        "type": "硬件",
        "deviceId": "DEVICE1234",
        "deviceName": "测试测温机器人2",
        "location": "F1-02-04",
        "msg": "",
        "createTime": "2025-11-05 12:23:33",
        "resolveState": "误报",
        "remark": "",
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
