from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ruleid: vygl.python.fastapi.cors-wildcard-credentials
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

regex_app = FastAPI()

# ruleid: vygl.python.fastapi.cors-wildcard-credentials
regex_app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=".*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

subdomain_app = FastAPI()

# ruleid: vygl.python.fastapi.cors-wildcard-credentials
subdomain_app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=".*\\.example\\.com",
    allow_credentials=True,
)

safe_app = FastAPI()

# ok: vygl.python.fastapi.cors-wildcard-credentials
safe_app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.example.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization"],
)

# Mitigation named by the message: enumerate an explicit allow-list of trusted
# origins instead of a wildcard, while still allowing credentials.
ALLOWED_ORIGINS = ["https://app.example.com", "https://admin.example.com"]

allowlist_app = FastAPI()

# ok: vygl.python.fastapi.cors-wildcard-credentials
allowlist_app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization"],
)

anchored_app = FastAPI()

# ok: vygl.python.fastapi.cors-wildcard-credentials
anchored_app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https://(app|admin)\.example\.com$",
    allow_credentials=True,
)
