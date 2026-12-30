from bycco.settings import LOG_CONFIG

COLORLOG = True

# EMAIL = {
#     "backend": "SMTP",
#     "host": "server.chessdevil.be",
#     "port": "1025",
#     "sender": "noreply@bycco.be",
#     "bcc_reservation": "ruben.decrop@gmail.com,floreal@bycco.be",
#     "bcc_registration": "ruben.decrop@gmail.com,luc.cornet@bycco.be",
# }

EMAIL = {
    "backend": "GMAIL",
    "sender": "ruben.decrop@@bycco.be",
    "account": "ruben.decrop@bycco.be",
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

SECRETS_PATH = "./share/secrets"

TEMPLATES_PATH = "./src/bycco/templates"

# change logging to console
LOG_CONFIG["loggers"]["bycco"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["reddevil"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["fastapi"]["handlers"] = ["console"]
LOG_CONFIG["loggers"]["uvicorn"]["handlers"] = ["console"]
LOG_CONFIG["handlers"]["application"]["filename"] = "./logs/app.log"
LOG_CONFIG["handlers"]["uvicorn"]["filename"] = "./logs/app.log"
