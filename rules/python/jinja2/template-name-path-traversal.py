import jinja2
from flask import Flask, render_template, request
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)
env = Environment(loader=FileSystemLoader("templates"))


@app.route("/page")
def page():
    name = request.args.get("tpl")
    # ruleid: vygl.python.jinja2.template-name-path-traversal
    return env.get_template(name).render()


@app.route("/select")
def select():
    name = request.args.get("tpl")
    # ruleid: vygl.python.jinja2.template-name-path-traversal
    return env.select_template(name).render()


@app.route("/render")
def render_page():
    name = request.args.get("view")
    # ruleid: vygl.python.jinja2.template-name-path-traversal
    return render_template(name, user="x")


def django_view(request):
    from django.shortcuts import render
    name = request.GET.get("tpl")
    # ruleid: vygl.python.jinja2.template-name-path-traversal
    return render(request, name)


@app.route("/inline")
def inline():
    name = request.values.get("tpl")
    # ruleid: vygl.python.jinja2.template-name-path-traversal
    return jinja2.Environment(loader=FileSystemLoader("templates")).get_template(name).render()


@app.route("/safe")
def safe_page():
    # constant template name
    # ok: vygl.python.jinja2.template-name-path-traversal
    return render_template("index.html", user="x")
