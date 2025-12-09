from flask import Blueprint

api = Blueprint("temperature", __name__, url_prefix="/temperature")

entries = [
    {
        "id": "1",
        "yard": "9",
        "bay": 30,
        "layer": 2,
        "containerNo": "CN000001",
        "actualTemp": -24,
        "setTemp": -24,
        "img": "",
        "recordedAt": "2025-11-02 13:09:23",
        "isTempDetected": True,
        "isOCRDetected": True,
        "isConfirmed": False,
    },
    {
        "id": "2",
        "yard": "9",
        "bay": 30,
        "layer": 2,
        "containerNo": "CN000002",
        "actualTemp": -19,
        "setTemp": -19,
        "img": "",
        "recordedAt": None,
        "isTempDetected": False,
        "isOCRDetected": False,
        "isConfirmed": False,
    },
    {
        "id": "3",
        "yard": "9",
        "bay": 30,
        "layer": 2,
        "containerNo": "CN000003",
        "actualTemp": -30,
        "setTemp": -30,
        "img": "",
        "recordedAt": "2025-11-02 13:09:23",
        "isTempDetected": None,
        "isOCRDetected": True,
        "isConfirmed": True,
    },
    {
        "id": "1",
        "yard": "9",
        "bay": 30,
        "layer": 2,
        "containerNo": "CN000001",
        "actualTemp": 999,
        "setTemp": 999,
        "img": "",
        "recordedAt": "2025-11-02 13:09:23",
        "isTempDetected": None,
        "isOCRDetected": False,
        "isConfirmed": False,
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
