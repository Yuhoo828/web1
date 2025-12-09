from flask import Blueprint

api = Blueprint("dev-api", __name__, url_prefix="/dev-api")

from . import auth, system, inspection, record, alarm, device

api.register_blueprint(auth.api)
api.register_blueprint(system.api)
api.register_blueprint(inspection.api)
api.register_blueprint(record.api)
api.register_blueprint(alarm.api)
api.register_blueprint(device.api)
