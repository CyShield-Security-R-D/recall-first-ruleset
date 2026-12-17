from .models import User

ALLOWED_SORT = {"name", "created_at"}


def list_sorted(request):
    sort = request.GET.get("sort")
    # ruleid: vygl.python.django.queryset-orderby-dynamic-sqli
    return User.objects.all().order_by(sort)


def list_values(request):
    col = request.GET["col"]
    # ruleid: vygl.python.django.queryset-orderby-dynamic-sqli
    return User.objects.values(col)


def list_distinct(request):
    field = request.query_params.get("field")
    # ruleid: vygl.python.django.queryset-orderby-dynamic-sqli
    return User.objects.distinct(field)


def list_sorted_safe(request):
    sort = request.GET.get("sort")
    if sort not in ALLOWED_SORT:
        sort = "name"
    # ok: vygl.python.django.queryset-orderby-dynamic-sqli
    return User.objects.all().order_by("name")


def list_sorted_allowlisted(request):
    sort = request.GET.get("sort")
    if sort in ALLOWED_SORT:
        # ok: vygl.python.django.queryset-orderby-dynamic-sqli
        return User.objects.all().order_by(sort)
    return User.objects.all()


def list_values_allowlisted(request):
    col = request.GET.get("col")
    # ok: vygl.python.django.queryset-orderby-dynamic-sqli
    return User.objects.values(col if col in ALLOWED_SORT else "name")
