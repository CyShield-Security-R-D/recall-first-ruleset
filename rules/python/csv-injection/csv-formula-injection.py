import csv
import io

from django.http import HttpResponse
from flask import request as flask_request


def export_feedback(request):
    reply = HttpResponse(content_type="text/csv")
    out = csv.writer(reply)
    comment = request.POST.get("comment")
    # ruleid: vygl.python.csv-injection.csv-formula-injection
    out.writerow(["feedback", comment])
    return reply


def export_search_terms(request):
    sink = io.StringIO()
    out = csv.writer(sink)
    collected = [["term"]]
    collected.append([request.GET["q"]])
    # ruleid: vygl.python.csv-injection.csv-formula-injection
    out.writerows(collected)
    return HttpResponse(sink.getvalue(), content_type="text/csv")


def export_feedback_neutralised(request):
    reply = HttpResponse(content_type="text/csv")
    out = csv.writer(reply)
    comment = request.POST.get("comment", "").lstrip("=+-@\t\r")
    # ok: vygl.python.csv-injection.csv-formula-injection
    out.writerow(["feedback", comment])
    return reply


def export_static_header(request):
    reply = HttpResponse(content_type="text/csv")
    out = csv.writer(reply)
    # ok: vygl.python.csv-injection.csv-formula-injection
    out.writerow(["feedback", "created_at", "author"])
    return reply
