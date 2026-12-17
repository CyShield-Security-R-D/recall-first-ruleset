import json
import os

import pymysql

pool = pymysql.connect(host=os.environ["DB_HOST"], user="orders_ro", database="orders")


def find_orders_handler(event, context):
    customer = event["queryStringParameters"]["customer"]
    with pool.cursor() as cur:
        # ruleid: vygl.python.sql.lambda-event-sql-string-injection
        cur.execute("SELECT id, total FROM orders WHERE customer = '" + customer + "'")
        return {"statusCode": 200, "body": json.dumps(cur.fetchall())}


def cancel_order_handler(event, context):
    details = json.loads(event.get("body"))
    statement = f"UPDATE orders SET state = 'cancelled' WHERE ref = '{details['ref']}'"
    with pool.cursor() as cur:
        # ruleid: vygl.python.sql.lambda-event-sql-string-injection
        cur.execute(statement)
    return {"statusCode": 204}


def find_orders_bound_handler(event, context):
    customer = event["queryStringParameters"]["customer"]
    with pool.cursor() as cur:
        # ok: vygl.python.sql.lambda-event-sql-string-injection
        cur.execute("SELECT id, total FROM orders WHERE customer = %s", (customer,))
        return {"statusCode": 200, "body": json.dumps(cur.fetchall())}


def order_lines_handler(event, context):
    order_no = int(event["pathParameters"]["order"])
    with pool.cursor() as cur:
        # ok: vygl.python.sql.lambda-event-sql-string-injection
        cur.execute("SELECT sku, qty FROM order_lines WHERE order_id = %d" % order_no)
        return {"statusCode": 200, "body": json.dumps(cur.fetchall())}


def heartbeat_handler(event, context):
    with pool.cursor() as cur:
        # ok: vygl.python.sql.lambda-event-sql-string-injection
        cur.execute("SELECT 1")
    return {"statusCode": 200}
