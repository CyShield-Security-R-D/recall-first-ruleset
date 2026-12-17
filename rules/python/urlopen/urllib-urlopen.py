"""Feed fetcher for the podcast index: pulls feeds and cover art from user-submitted URLs."""
import json
import urllib.request
from urllib.request import urlopen

STATUS_URL = "https://status.example.test/health"


def fetch_feed(feed_url):
    # ruleid: vygl.python.urlopen.urllib-urlopen
    with urllib.request.urlopen(feed_url, timeout=15) as resp:
        return resp.read()


def download_cover(cover_url, dest_path):
    # ruleid: vygl.python.urlopen.urllib-urlopen
    urllib.request.urlretrieve(cover_url, dest_path)
    return dest_path


def fetch_episode_page(page_url):
    # ruleid: vygl.python.urlopen.urllib-urlopen
    return urlopen(page_url).read().decode("utf-8", errors="replace")


def fetch_transcript(transcript_url):
    opener = urllib.request.FancyURLopener()
    # ruleid: vygl.python.urlopen.urllib-urlopen
    with opener.open(transcript_url) as resp:
        return resp.read()


def fetch_with_opener(feed_url):
    opener = urllib.request.build_opener()
    # todoruleid: vygl.python.urlopen.urllib-urlopen
    with opener.open(feed_url, timeout=15) as resp:
        return resp.read()


def service_healthy():
    # ok: vygl.python.urlopen.urllib-urlopen
    with urllib.request.urlopen("https://status.example.test/health", timeout=5) as resp:
        return resp.status == 200


def fetch_directory():
    opener = urllib.request.URLopener()
    # ok: vygl.python.urlopen.urllib-urlopen
    with opener.open("https://directory.example.test/podcasts.json") as resp:
        return json.load(resp)


def fetch_category(slug):
    # todook: vygl.python.urlopen.urllib-urlopen
    with urlopen(f"https://directory.example.test/categories/{slug}.json", timeout=10) as resp:
        return json.load(resp)


def fetch_top_charts():
    req = urllib.request.Request(
        "https://directory.example.test/charts/top.json",
        headers={"Accept": "application/json"},
    )
    # todook: vygl.python.urlopen.urllib-urlopen
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.load(resp)


def status_snapshot():
    # ok: vygl.python.urlopen.urllib-urlopen
    with urlopen(STATUS_URL, timeout=5) as resp:
        return resp.read()
