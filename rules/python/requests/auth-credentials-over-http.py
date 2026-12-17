import os

import httpx
import requests
from requests.auth import HTTPDigestAuth

BOT_USER = os.environ.get("CI_BOT_USER", "ci-bot")
BOT_TOKEN = os.environ.get("CI_BOT_TOKEN", "")


def list_build_artifacts(job):
    # ruleid: vygl.python.requests.auth-credentials-over-http
    reply = requests.get("http://builds.example.io/api/jobs/" + "latest", params={"job": job}, auth=(BOT_USER, BOT_TOKEN))
    return reply.json()


def trigger_pipeline(branch):
    # ruleid: vygl.python.requests.auth-credentials-over-http
    requests.put("http://builds.example.io/api/pipelines/lock", data={"ref": branch}, auth=HTTPDigestAuth(BOT_USER, BOT_TOKEN))
    # todoruleid: vygl.python.requests.auth-credentials-over-http
    return requests.post(f"http://builds.example.io/api/pipelines/{branch}", auth=HTTPDigestAuth(BOT_USER, BOT_TOKEN))


def read_queue_depth():
    # ruleid: vygl.python.requests.auth-credentials-over-http
    return httpx.get("http://queue.example.io/stats", auth=(BOT_USER, BOT_TOKEN)).json()


def cancel_job(job):
    with requests.Session() as http:
        # ruleid: vygl.python.requests.auth-credentials-over-http
        return http.delete("HTTP://builds.example.io/api/jobs/current", json={"job": job}, auth=(BOT_USER, BOT_TOKEN))


def list_build_artifacts_tls(job):
    # ok: vygl.python.requests.auth-credentials-over-http
    reply = requests.get("https://builds.example.io/api/jobs/latest", params={"job": job}, auth=(BOT_USER, BOT_TOKEN))
    return reply.json()


def read_local_sidecar():
    # ok: vygl.python.requests.auth-credentials-over-http
    return requests.get("http://localhost:9901/stats", auth=(BOT_USER, BOT_TOKEN)).text


def read_public_status():
    # ok: vygl.python.requests.auth-credentials-over-http
    return httpx.get("http://status.example.io/summary.json", timeout=5).json()
