import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# ruleid: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/files", StaticFiles(directory="/"), name="files")

# ruleid: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/cwd", StaticFiles(directory="."), name="cwd")

# ruleid: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/home", StaticFiles(directory=os.path.expanduser("~")), name="home")

# ruleid: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/env", StaticFiles(directory=os.environ["STATIC_DIR"]), name="env")

# ruleid: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/dyn", StaticFiles(directory=os.path.join("/srv", os.getenv("SUB", ""))), name="dyn")

# ok: vygl.python.fastapi.staticfiles-traversal-broad-base
app.mount("/static", StaticFiles(directory="app/static"), name="static")
