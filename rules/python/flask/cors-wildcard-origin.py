from flask import Flask, request
from flask_cors import CORS, cross_origin

app = Flask(__name__)

# ruleid: vygl.python.flask.cors-wildcard-origin
CORS(app, origins="*")

# ruleid: vygl.python.flask.cors-wildcard-origin
CORS(app, resources={r"/api/*": {"origins": ["*"]}}, supports_credentials=True)


@app.route("/data")
# ruleid: vygl.python.flask.cors-wildcard-origin
@cross_origin(origins="*")
def data():
    return "{}"


@app.route("/reflect")
def reflect():
    origin = request.headers.get("Origin")
    resp = app.make_response("{}")
    # ruleid: vygl.python.flask.cors-wildcard-origin
    resp.headers["Access-Control-Allow-Origin"] = origin
    return resp


@app.route("/star")
def star():
    resp = app.make_response("{}")
    # ruleid: vygl.python.flask.cors-wildcard-origin
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp


# ok: vygl.python.flask.cors-wildcard-origin
CORS(app, origins=["https://app.example.com"])
