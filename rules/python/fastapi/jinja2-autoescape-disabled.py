import jinja2
from jinja2 import Environment, FileSystemLoader, select_autoescape

# ruleid: vygl.python.fastapi.jinja2-autoescape-disabled
env_default = jinja2.Environment(loader=FileSystemLoader("templates"))

# ruleid: vygl.python.fastapi.jinja2-autoescape-disabled
env_off = Environment(loader=FileSystemLoader("templates"), autoescape=False)

# ok: vygl.python.fastapi.jinja2-autoescape-disabled
env_on = Environment(loader=FileSystemLoader("templates"), autoescape=True)

# ok: vygl.python.fastapi.jinja2-autoescape-disabled
env_select = Environment(
    loader=FileSystemLoader("templates"),
    autoescape=select_autoescape(["html", "xml"]),
)
