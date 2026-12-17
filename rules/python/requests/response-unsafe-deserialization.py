import pickle

import requests
import yaml


def load_pickle_response():
    body = requests.get("https://api.example.com/state", timeout=10).content
    # ruleid: vygl.python.requests.response-unsafe-deserialization
    return pickle.loads(body)


def load_yaml_response():
    body = requests.get("https://api.example.com/config", timeout=10).text
    # ruleid: vygl.python.requests.response-unsafe-deserialization
    return yaml.load(body, Loader=yaml.FullLoader)


def load_json_response():
    # ok: vygl.python.requests.response-unsafe-deserialization
    return requests.get("https://api.example.com/state", timeout=10).json()


def load_safe_yaml_response():
    body = requests.get("https://api.example.com/config", timeout=10).text
    # ok: vygl.python.requests.response-unsafe-deserialization
    return yaml.safe_load(body)


def load_from_s3(bucket, key):
    # `bucket.get(key).content` is an S3-style object fetch, not a requests
    # Session. The old rule sourced `$SESSION.get(...).content` on any receiver;
    # anchored to a session/client name it does not, so this is not flagged.
    body = bucket.get(key).content
    # ok: vygl.python.requests.response-unsafe-deserialization
    return pickle.loads(body)
