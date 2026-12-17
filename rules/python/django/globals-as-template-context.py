import django
from django.shortcuts import redirect, render
from django.template.loader import get_template

SITE_NAME = "Parcel Tracker"


def depot_overview(request):
    depots = ["north", "harbour"]
    # ruleid: vygl.python.django.globals-as-template-context
    return render(request, "depots/overview.html", globals())


def depot_detail(request, depot_id):
    page = get_template("depots/detail.html")
    everything = globals()
    # ruleid: vygl.python.django.globals-as-template-context
    return django.http.HttpResponse(page.render(everything, request))


def courier_roster(request):
    couriers = ["ines", "tomasz"]
    # ruleid: vygl.python.django.globals-as-template-context
    return render(request, "couriers/roster.html", globals(), status=200)


def courier_profile(request, courier_id):
    # ok: vygl.python.django.globals-as-template-context
    return render(request, "couriers/profile.html", {"courier_id": courier_id, "site": SITE_NAME})


def parcel_status(request, code):
    page = get_template("parcels/status.html")
    # ok: vygl.python.django.globals-as-template-context
    return django.http.HttpResponse(page.render({"code": code}, request))


def debug_dump(request):
    if not request.user.is_staff:
        return redirect("depot-overview")
    # ok: vygl.python.django.globals-as-template-context
    names = sorted(globals())
    return render(request, "debug/names.html", {"names": names})
