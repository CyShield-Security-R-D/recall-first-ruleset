import os

from sqlmodel import Session, text


def by_name(request, session: Session):
    name = request.args.get("name")
    # ruleid: vygl.python.sqlalchemy.sqlmodel-exec-text-injection
    return session.exec(text("SELECT * FROM users WHERE name = '" + name + "'")).all()


def by_id(request, session: Session):
    uid = request.query_params.get("id")
    # ruleid: vygl.python.sqlalchemy.sqlmodel-exec-text-injection
    return session.exec(text(f"SELECT * FROM users WHERE id = {uid}")).all()


def by_role(session: Session):
    role = os.environ["ROLE"]
    # ruleid: vygl.python.sqlalchemy.sqlmodel-exec-text-injection
    return session.execute(text("SELECT * FROM users WHERE role = '%s'" % role)).all()


def safe(request, session: Session):
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.sqlmodel-exec-text-injection
    return session.exec(text("SELECT * FROM users WHERE name = :n"), params={"n": name}).all()


def by_name_bound(request, session: Session):
    # The statement text is built without request data; the request value is
    # passed as a bound parameter.
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.sqlmodel-exec-text-injection
    return session.execute(text(load_statement("users_by_name")), {"name": name}).all()
