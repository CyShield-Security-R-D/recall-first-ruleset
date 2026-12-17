# Semantic tests for vygl.python.django.cursor-execute-fstring-sqli (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
from django.db import connection
from django.db.models.expressions import RawSQL
from django.http import JsonResponse
from django.views import View

from shop.models import Product

QUERY = "SELECT id, name FROM shop_product WHERE name = %s"


def search(request):
    q = request.GET.get("q", "")
    with connection.cursor() as cur:
        # ruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute(f"SELECT id, name FROM shop_product WHERE name = '{q}'")
        return JsonResponse(cur.fetchall(), safe=False)


def raw_products(request):
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    rows = Product.objects.raw("SELECT * FROM shop_product WHERE sku = '%s'" % request.POST["sku"])
    return JsonResponse([p.id for p in rows], safe=False)


def annotated(request):
    col = request.GET["col"]
    # ruleid: vygl.python.django.cursor-execute-fstring-sqli
    return Product.objects.annotate(v=RawSQL("SELECT " + col + " FROM shop_product", []))


class ProductSearch(View):
    def get(self, request):
        term = self.request.GET.get("term")
        with connection.cursor() as cur:
            # ruleid: vygl.python.django.cursor-execute-fstring-sqli
            cur.execute("SELECT id FROM shop_product WHERE name LIKE '%" + term + "%'")
            return JsonResponse(cur.fetchall(), safe=False)


def params(request):
    with connection.cursor() as cur:
        # ok: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT id FROM shop_product WHERE name = %s", [request.GET.get("q")])
        return JsonResponse(cur.fetchall(), safe=False)


def params_constant(request):
    with connection.cursor() as cur:
        # ok: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute(QUERY, [request.GET.get("q")])
        return JsonResponse(cur.fetchall(), safe=False)


def raw_params(request):
    # ok: vygl.python.django.cursor-execute-fstring-sqli
    rows = Product.objects.raw("SELECT * FROM shop_product WHERE sku = %s", [request.GET["sku"]])
    return JsonResponse([p.id for p in rows], safe=False)


def extra_params(request):
    # todook: vygl.python.django.cursor-execute-fstring-sqli
    qs = Product.objects.extra(where=["name = %s"], params=[request.GET["name"]])
    return JsonResponse([p.id for p in qs], safe=False)


def numeric(request):
    pid = int(request.GET["id"])
    with connection.cursor() as cur:
        # todook: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT * FROM shop_product WHERE id = " + str(pid))
        return JsonResponse(cur.fetchall(), safe=False)


def by_slug(request, slug):
    with connection.cursor() as cur:
        # todoruleid: vygl.python.django.cursor-execute-fstring-sqli
        cur.execute("SELECT * FROM shop_product WHERE slug = '%s'" % slug)
        return JsonResponse(cur.fetchall(), safe=False)


def orm_filter(request):
    # ok: vygl.python.django.cursor-execute-fstring-sqli
    return JsonResponse(list(Product.objects.filter(name=request.GET.get("q")).values()), safe=False)
