import pandas as pd
import pandas


def load_upload(path):
    # ruleid: vygl.python.pyyaml.pandas-read-pickle
    return pd.read_pickle(path)


def load_url(url):
    # ruleid: vygl.python.pyyaml.pandas-read-pickle
    return pandas.read_pickle(url)


def load_parquet(path):
    # ok: vygl.python.pyyaml.pandas-read-pickle
    return pd.read_parquet(path)


def load_csv(path):
    # ok: vygl.python.pyyaml.pandas-read-pickle
    return pd.read_csv(path)
