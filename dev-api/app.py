from flask import Flask, Response, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.before_request
def log():
    try:
        print(request.json)
    except Exception:
        pass


@app.after_request
def log(resp: Response):
    if request.method == "OPTIONS":
        resp.status_code = 200
    return resp


from routers import api

app.register_blueprint(api)


if __name__ == '__main__':
    app.run('0.0.0.0', 5000, debug=True)
