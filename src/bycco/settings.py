# Copyright 2022-2026 Chessdevil Consulting
# Copyright 2015-2026 Ruben Decrop

import logging
import logging.config
import os
import os.path
from pathlib import Path

BYCCO_MODE = os.environ.get("BYCCO_MODE", "production")

COLORLOG = False

EMAIL = {
    "backend": os.environ.get("EMAIL_BACKEND", "GMAIL"),
    "sender": "ruben.decrop@bycco.be",
    "bcc_reservation": "reservation@bycco.be",
    "bcc_registration": "registration@bycco.be",
    "account": "ruben.decrop@bycco.be",
}

FILESTORE = {
    "manager": "file",
    "path": Path("/opt/app.bycco.be/config"),
}

GOOGLE_CLIENT_ID = (
    "464711449307-7j2oecn3mkfs1eh3o7b5gh8np3ebhrdp.apps.googleusercontent.com"
)
GOOGLE_LOGIN_DOMAINS = ["bycco.be"]
GOOGLE_PROJECT_ID = "byccowebsiteprod"

JWT_ALGORITHM = "HS256"
JWT_SECRET = "levedetorrevanostende"

KBSB_HOST = "https://www.frbe-kbsb-ksb.be"

LOG_CONFIG = {
    "version": 1,
    "formatters": {
        "simple": {
            "format": "%(levelname)s: %(asctime)s %(name)s %(message)s",
        },
        "color": {
            "format": "%(log_color)s%(levelname)s%(reset)s: %(asctime)s %(bold)s%(name)s%(reset)s %(message)s",
            "()": "reddevil.core.colorlogfactory.c_factory",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "simple",
            "stream": "ext://sys.stderr",
        },
        "application": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "INFO",
            "formatter": "simple",
            "filename": "/opt/app.bycco.be/logs/app.log",
            "maxBytes": 5 * 1024 * 1024,  # 5 MB
            "backupCount": 3,
            "encoding": "utf-8",
        },
        "uvicorn": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "INFO",
            "formatter": "simple",
            "filename": "/opt/app.bycco.be/logs/uvicorn.log",
            "maxBytes": 5 * 1024 * 1024,  # 5 MB
            "backupCount": 3,
            "encoding": "utf-8",
        },
    },
    "loggers": {
        "bycco": {
            "handlers": ["application"],
            "level": "INFO",
            "propagate": False,
        },
        "reddevil": {
            "handlers": ["application"],
            "level": "INFO",
            "propagate": False,
        },
        "fastapi": {
            "handlers": ["application"],
            "level": "INFO",
            "propagate": False,
        },
        "uvicorn": {
            "handlers": ["uvicorn"],
            "level": "INFO",
            "propagate": False,
        },
    },
}

SECRETS = {
    "mongodb": {
        "name": "bycco-mongodb-prod",
        "manager": "filejson",
    },
    "gmail": {
        "name": "bycco-gmail-prod",
        "manager": "filejson",
    },
}

SECRETS_PATH = Path(os.environ.get("SECRETS_PATH", "/opt/app.bycco.be/config/secrets"))

TEMPLATES_MODULE = "bycco"

TOKEN = {
    "timeout": 180,  # timeout in minutes
    "secret": "kennehvrowe,endaklaagtendazaagt",
    "algorithm": "HS256",
    "nocheck": False,
}

ls = "No local settings found"

if BYCCO_MODE == "local":
    ls = "importing local settings"
    from env_local import *  # noqa: F403


if BYCCO_MODE == "prodtest":
    ls = "importing prodtest settings"
    from env_prodtest import *  # noqa: F403

if COLORLOG:
    LOG_CONFIG["handlers"]["console"]["formatter"] = "color"  # type: ignore

logging.config.dictConfig(LOG_CONFIG)
logger = logging.getLogger(__name__)
logger.info(ls)
