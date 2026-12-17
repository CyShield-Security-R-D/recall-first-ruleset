import jwt
from flask import Flask, request

app = Flask(__name__)
SECRET = "load-from-env"


@app.route("/a")
def decode_verify_false():
    token = request.headers.get("Authorization", "")
    # ruleid: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token, SECRET, verify=False)


@app.route("/b")
def decode_no_sig():
    token = request.headers.get("Authorization", "")
    # ruleid: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token, SECRET, options={"verify_signature": False})


@app.route("/c")
def decode_alg_none():
    token = request.headers.get("Authorization", "")
    # ruleid: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token, SECRET, algorithms=["none"])


@app.route("/d")
def decode_no_algorithms():
    token = request.headers.get("Authorization", "")
    # ruleid: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token, SECRET)


@app.route("/e")
def decode_token_only():
    token = request.headers.get("Authorization", "")
    # ruleid: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token)


@app.route("/safe")
def decode_safe():
    token = request.headers.get("Authorization", "")
    # ok: vygl.python.flask.jwt-verification-disabled
    return jwt.decode(token, SECRET, algorithms=["HS256"])
