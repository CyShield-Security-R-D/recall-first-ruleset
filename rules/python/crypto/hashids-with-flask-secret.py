import os

from flask import Flask, current_app
from hashids import Hashids

shop = Flask(__name__)
shop.config.from_envvar("SHOP_SETTINGS")

# ruleid: vygl.python.crypto.hashids-with-flask-secret
order_codec = Hashids(salt=shop.config["SECRET_KEY"], min_length=10)

# ruleid: vygl.python.crypto.hashids-with-flask-secret
coupon_codec = Hashids(min_length=6, salt=shop.config.get("SECRET_KEY"))


def public_ticket_id(ticket_pk):
    # ruleid: vygl.python.crypto.hashids-with-flask-secret
    codec = Hashids(salt=current_app.config.get("SECRET_KEY", ""), alphabet="abcdefghjkmnpqrstuvwxyz23456789")
    return codec.encode(ticket_pk)


# ok: vygl.python.crypto.hashids-with-flask-secret
invoice_codec = Hashids(salt=shop.config["HASHIDS_SALT"], min_length=10)

# ok: vygl.python.crypto.hashids-with-flask-secret
refund_codec = Hashids(salt=os.environ["REFUND_ID_SALT"])


def public_shipment_id(shipment_pk):
    # ok: vygl.python.crypto.hashids-with-flask-secret
    codec = Hashids(min_length=12)
    return codec.encode(shipment_pk)
