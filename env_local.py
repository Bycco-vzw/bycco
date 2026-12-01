from bycco.settings import LOG_CONFIG

COLORLOG = True

EMAIL = {
    "backend": "SMTP",
    "host": "maildev.decrop.net",
    "port": "1025",
    "sender": "noreply@bycco.be",
    "bcc_reservation": "ruben.decrop@gmail.com,floreal@bycco.be",
    "bcc_registration": "ruben.decrop@gmail.com,luc.cornet@bycco.be",
}


SECRETS = {
    "mongodb": {
        "name": "bycco-mongodb-dev",
        "manager": "filejson",
    },
    "gmail": {
        "name": "bycco-gmail-prod",
        "manager": "filejson",
    },
    "statamic": {
        "name": "statamic-server",
        "manager": "filejson",
    },
    "known-hosts": {
        "name": "known-hosts",
        "manager": "filejson",
    },
}

TEMPLATES_PATH = "./backend/bycco/templates"

# change logging to console
LOG_CONFIG["loggers"]["bycco"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["reddevil"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["fastapi"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["uvicorn"]["handlers"] = ["console"]
