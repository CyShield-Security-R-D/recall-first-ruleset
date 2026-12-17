import feedparser
import pandas
import pandas as pd
import lxml.etree
import lxml.objectify
import weasyprint
import pdfkit
import PIL.Image as Image

import flask
from flask import request

app = flask.Flask(__name__)

ALLOWED = {"https://feeds.example.com/rss"}


@app.route("/feed")
def feed():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return feedparser.parse(url)


@app.route("/csv")
def csv():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pandas.read_csv(url).to_json()


@app.route("/json-frame")
def json_frame():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pandas.read_json(url).to_json()


@app.route("/scrape")
def scrape():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pandas.read_html(url)


@app.route("/read-xml")
def read_xml():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pd.read_xml(url)


@app.route("/read-table")
def read_table():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pd.read_table(url)


@app.route("/read-parquet")
def read_parquet():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pd.read_parquet(url)


@app.route("/image")
def image():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return Image.open(url)


@app.route("/xml")
def xml():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return lxml.etree.parse(url)


@app.route("/objectify")
def objectify():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return lxml.objectify.parse(url)


@app.route("/browser")
def browser():
    url = request.args.get("url")
    driver = make_driver()
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    driver.get(url)


@app.route("/playwright")
def playwright():
    url = request.args.get("url")
    page = make_page()
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    page.goto(url)


@app.route("/pdf")
def pdf():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return weasyprint.HTML(url=url).write_pdf()


@app.route("/pdf-kit")
def pdf_kit():
    url = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-data-fetch-libraries
    return pdfkit.from_url(url, "out.pdf")


@app.route("/safe-feed")
def safe_feed():
    url = request.args.get("url")
    if url in ALLOWED:
        # ok: vygl.python.requests.ssrf-data-fetch-libraries
        return feedparser.parse(url)
    return "rejected"


@app.route("/constant-feed")
def constant_feed():
    # ok: vygl.python.requests.ssrf-data-fetch-libraries
    return feedparser.parse("https://feeds.example.com/rss")


@app.route("/dataset")
def dataset():
    # The location comes from configuration; the request value only selects
    # the column separator.
    sep = request.args.get("sep")
    # ok: vygl.python.requests.ssrf-data-fetch-libraries
    return pd.read_csv(app.config["DATASET_URL"], sep=sep).to_json()
