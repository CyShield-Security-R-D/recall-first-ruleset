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
