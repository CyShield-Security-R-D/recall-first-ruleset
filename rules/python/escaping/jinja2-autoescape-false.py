"""HTML rendering for the notification service.

jinja2 is an optional dependency here, so every helper imports it lazily.
"""
TEMPLATE_ROOT = "templates/notify"


def order_email_env():
    import jinja2
    # ruleid: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(loader=jinja2.FileSystemLoader(TEMPLATE_ROOT))


def weekly_digest_env():
    import jinja2
    # ruleid: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(
        loader=jinja2.FileSystemLoader(TEMPLATE_ROOT + "/digest"),
        autoescape=False,
        trim_blocks=True,
    )


def status_page_env():
    import jinja2
    # ok: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(loader=jinja2.FileSystemLoader(TEMPLATE_ROOT), autoescape=True)


def invoice_env():
    import jinja2
    from jinja2 import select_autoescape
    # ok: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(
        loader=jinja2.PackageLoader("notify", "invoices"),
        autoescape=select_autoescape(["html", "xml"]),
    )


def inline_snippet_env():
    import jinja2
    # ok: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(autoescape=jinja2.select_autoescape(default_for_string=True))


def mixed_format_env():
    import jinja2
    # todook: vygl.python.escaping.jinja2-autoescape-false
    return jinja2.Environment(
        loader=jinja2.FileSystemLoader(TEMPLATE_ROOT),
        autoescape=lambda name: name is None or name.endswith((".html", ".htm")),
    )


def receipt_env():
    from jinja2 import DictLoader, Environment
    # ruleid: vygl.python.escaping.jinja2-autoescape-false
    return Environment(loader=DictLoader({"receipt.html": "<p>Thanks, {{ customer }}</p>"}))
