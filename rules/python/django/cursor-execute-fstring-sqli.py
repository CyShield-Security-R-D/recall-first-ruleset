from django.db import connection
from django.db.models.expressions import RawSQL
from .models import User


def search_users_raw(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.raw("SELECT * FROM users WHERE name = '" + name + "'")


def filter_users_extra(request):
    role = request.POST.get("role")
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.all().extra(where="role = '%s'" % role)


def order_extra(request):
    col = request.GET.get("sort")
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.all().extra(order_by=[col])


def run_cursor(request):
    uid = request.GET["id"]
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT * FROM users WHERE id = " + uid)
        return cur.fetchall()


def run_cursor_fstring(request):
    uid = request.data.get("id")
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute(f"SELECT * FROM users WHERE id = {uid}")
        return cur.fetchall()


def run_executemany(request):
    ids = request.POST.get("ids")
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.executemany("DELETE FROM users WHERE id = " + ids, [])


def raw_using(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.using("replica").raw("SELECT * FROM users WHERE name = '" + name + "'")


def rawsql_annotate(request):
    frag = request.GET.get("frag")
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.annotate(v=RawSQL("SELECT 1 WHERE x = " + frag, []))


def model_raw(request):
    name = request.GET["name"]
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return User.raw(f"SELECT * FROM users WHERE name = '{name}'")


def run_executescript(request):
    sql = request.body
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.executescript("DROP TABLE " + sql)


def run_callproc(request):
    p = request.GET.get("proc")
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.callproc("sp_" + p, [])


def kwargs_source(request, **kwargs):
    uid = request.resolver_match.kwargs["id"]
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT * FROM users WHERE id = " + uid)


def search_users_safe(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.cursor-execute-fstring-sqli
    return User.objects.raw("SELECT * FROM users WHERE name = %s", [name])


def run_cursor_safe(request):
    uid = request.GET["id"]
    with connection.cursor() as cur:
        # ok: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT * FROM users WHERE id = %s", [uid])
        return cur.fetchall()


def run_cursor_bound_param(request):
    # The statement text is built without request data; the request value is
    # passed as a bound parameter.
    uid = request.GET["id"]
    stmt = load_statement("user_by_id")
    with connection.cursor() as cur:
        # ok: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute(stmt, [uid])
        return cur.fetchall()
