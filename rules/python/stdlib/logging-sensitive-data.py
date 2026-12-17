import logging

logger = logging.getLogger(__name__)


def log_login(username, password):
    # ruleid: vygl.python.stdlib.logging-sensitive-data
    logger.info("login attempt %s %s", username, password)


def log_token(api_token):
    # ruleid: vygl.python.stdlib.logging-sensitive-data
    logging.debug("using token %s", api_token)


def log_secret(secret_key):
    # ruleid: vygl.python.stdlib.logging-sensitive-data
    print("secret is", secret_key)


def log_headers(request):
    # ruleid: vygl.python.stdlib.logging-sensitive-data
    logger.info(request.headers)


def log_session(session_cookie):
    # ruleid: vygl.python.stdlib.logging-sensitive-data
    logger.error("session cookie: %s", session_cookie)


def safe_log(username):
    # ok: vygl.python.stdlib.logging-sensitive-data
    logger.info("login attempt for user %s", username)


def safe_redacted(password):
    # ok: vygl.python.stdlib.logging-sensitive-data
    logger.info("password length %d", len(password))
