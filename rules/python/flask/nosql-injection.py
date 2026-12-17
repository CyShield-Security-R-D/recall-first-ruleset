from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)
db = MongoClient().app
users = db.users


@app.route("/login", methods=["POST"])
def login():
    creds = request.get_json()
    # ruleid: vygl.python.flask.nosql-injection
    user = users.find_one({"user": creds["user"], "pass": creds["pass"]})
    return str(user)


@app.route("/search")
def search():
    q = request.args.get("q")
    # ruleid: vygl.python.flask.nosql-injection
    matches = users.find({"name": q})
    return str(list(matches))


@app.route("/delete", methods=["POST"])
def delete():
    body = request.get_json()
    # ruleid: vygl.python.flask.nosql-injection
    users.delete_one({"_id": body["id"]})
    return "ok"


@app.route("/update", methods=["POST"])
def update():
    body = request.get_json()
    # ruleid: vygl.python.flask.nosql-injection
    users.update_one({"_id": body["id"]}, {"$set": {"seen": True}})
    return "ok"


@app.route("/safe")
def safe():
    name = request.args.get("name")
    # ok: vygl.python.flask.nosql-injection
    return str(list(users.find({"name": str(name)})))
