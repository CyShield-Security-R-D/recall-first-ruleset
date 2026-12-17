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


def list_filtered_literal_order(request):
    # The queryset is filtered with request data, but the ordering / projection
    # columns are literals: the field-name argument is not attacker-controlled.
    queryset = User.objects.filter(team=request.GET.get("team"))
    # ok: vygl.python.django.queryset-orderby-dynamic-sqli
    queryset = queryset.order_by("-start_date")
    # ok: vygl.python.django.queryset-orderby-dynamic-sqli
    ids = queryset.values_list("user_id", flat=True)
    # ok: vygl.python.django.queryset-orderby-dynamic-sqli
    return queryset.order_by("date", "consultant__username"), ids


def list_filtered_dynamic_order(request):
    queryset = User.objects.filter(team=request.GET.get("team"))
    # ruleid: vygl.python.django.queryset-orderby-dynamic-sqli
    return queryset.order_by("name", request.GET.get("then_by"))
