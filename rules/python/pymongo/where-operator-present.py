import bson

db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — $where with a dynamically-built JS body
# ---------------------------------------------------------------------------

def search_concat(min_age):
    # ruleid: vygl.python.pymongo.where-operator-present
    return list(db.users.find({"$where": "this.age > " + str(min_age)}))


def search_fstring(role):
    # ruleid: vygl.python.pymongo.where-operator-present
    return list(db.users.find({"$where": f"this.role == '{role}'"}))


def search_var(js_expr):
    # ruleid: vygl.python.pymongo.where-operator-present
    return list(db.users.find({"$where": js_expr}))


def search_code(expr):
    # ruleid: vygl.python.pymongo.where-operator-present
    return list(db.users.find({"$where": bson.Code(expr)}))


# ---------------------------------------------------------------------------
# SAFE — hardcoded constant JS body
# ---------------------------------------------------------------------------

def search_const():
    # ok: vygl.python.pymongo.where-operator-present
    return list(db.users.find({"$where": "this.active == true"}))
