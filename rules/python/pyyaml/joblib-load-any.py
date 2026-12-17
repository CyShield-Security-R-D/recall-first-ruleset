import joblib


def load_model(path):
    # ruleid: vygl.python.pyyaml.joblib-load-any
    return joblib.load(path)


def load_uploaded_model(upload):
    # ruleid: vygl.python.pyyaml.joblib-load-any
    model = joblib.load(upload)
    return model.predict


def dump_model(model, path):
    # ok: vygl.python.pyyaml.joblib-load-any
    return joblib.dump(model, path)
