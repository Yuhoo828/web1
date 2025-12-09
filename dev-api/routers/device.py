from flask import Blueprint

api = Blueprint("device", __name__, url_prefix="/device")


entries = [
    {
        "id": "RR00001",
        "name": "冷藏机器人1号",
        "type": "龙门吊",
        "vendor": "厂商1",
        "model": "MC420",
        "isNormal": True,
        "isEnabled": True,
        "isOnline": True,
        "yard": "F1",
        "bay": 1,
        "floor": 1,
        "ip": "192.168.1.2",
    },
    {
        "id": "RR00002",
        "name": "冷藏机器人2号",
        "type": "龙门吊",
        "vendor": "厂商1",
        "model": "DMN200系列",
        "isNormal": False,
        "isEnabled": False,
        "isOnline": False,
        "yard": "F2",
        "bay": 3,
        "floor": 3,
        "ip": "192.168.1.3",
    },
]


@api.get("/option")
def option():
    return {
        "data": {
            "types": [
                {"value": 0, "label": "门座式起重机（单臂架）"},
                {"value": 1, "label": "港口起重机（四连杆）"},
                {"value": 2, "label": "龙门吊"},
            ],
            "vendors": [
                {"value": 0, "label": "厂商1"},
                {"value": 1, "label": "厂商2"},
                {"value": 2, "label": "厂商3"},
            ],
            "yards": [
                {"value": "F1"},
                {"value": "F2"},
                {"value": "F3"},
            ],
            "bays": [
                {"value": 1},
                {"value": 3},
                {"value": 5},
                {"value": 7},
            ],
            "floors": [
                {"value": 1},
                {"value": 2},
                {"value": 3},
            ],
        }
    }


@api.get("/list")
def list():
    return {"rows": entries}


@api.get("/<id>")
def get(id):
    for i in entries:
        if i["id"] == id:
            return {"data": i}
