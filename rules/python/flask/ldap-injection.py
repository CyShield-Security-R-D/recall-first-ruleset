import ldap
from flask import Flask, request
from ldap.filter import escape_filter_chars

app = Flask(__name__)


@app.route("/user")
def lookup_user():
    uid = request.args.get("uid")
    conn = ldap.initialize("ldap://dir.example.com")
    flt = "(uid=" + uid + ")"
    # ruleid: vygl.python.flask.ldap-injection
    return str(conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, flt))


@app.route("/search")
def search():
    name = request.form.get("name")
    conn = ldap.initialize("ldap://dir.example.com")
    # ruleid: vygl.python.flask.ldap-injection
    return str(conn.search_ext_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, "(cn=%s)" % name))


@app.route("/safe")
def safe():
    uid = request.args.get("uid")
    conn = ldap.initialize("ldap://dir.example.com")
    flt = "(uid=" + escape_filter_chars(uid) + ")"
    # ok: vygl.python.flask.ldap-injection
    return str(conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, flt))
