from flask import Blueprint

api = Blueprint("record", __name__, url_prefix="/record")

from . import temperature, fault

api.register_blueprint(temperature.api)
api.register_blueprint(fault.api)
