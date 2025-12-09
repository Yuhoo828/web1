from flask import Blueprint

api = Blueprint("inspection", __name__, url_prefix="/inspection")

entries = [
    {
        "id": "IN202509030001",
        "name": "xxxx巡检",
        "deviceId": "R00001",
        "isEnabled": True,
        "weekdays": [1, 2, 3, 4, 5],
        "executionTime": ["8:30:00", "12:00:00"],
    },
    {
        "id": "IN202509150004",
        "name": "xxxx巡检",
        "deviceId": "R00001",
        "isEnabled": True,
        "weekdays": [0, 6],
        "executionTime": ["8:30:00", "12:00:00"],
    },
    {
        "id": "IN202509150003",
        "name": "xxxx巡检",
        "deviceId": "R00001",
        "isEnabled": False,
        "weekdays": [1, 3, 5],
        "executionTime": ["8:30:00", "12:00:00"],
    },
    {
        "id": "IN202509150001",
        "name": "xxxx巡检",
        "deviceId": "R00001",
        "isEnabled": True,
        "weekdays": [0, 1, 2, 3, 4, 5, 6],
        "executionTime": ["8:30:00", "12:00:00"],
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
