# Bycco website

## Installation

Make sure the following is installed

- npm
- yarn
- python 3.13 or higher
- uv
- poethepoet

For the frontend installation (vue app) do

- `cd frontend`
- `yarn`

For the backend installation (python app) do

- `uv sync`

The backend uses a mongodb database in the cloud

## Development environment

make a .env file containing something like

```text
BYCCO_MODE=prodtest
SECRETS_PATH=./share/secrets
```

where BYCCO_MODE can be local, prodtest, or production

- local uses local settings and a local mongodb
- prodtest uses local settings and the production mongodb database
- production uses production settings and the production mongodb

Running the frontend on port 3000

- `poe fe_run`

Running the backend on port 8000

- `poe be_run`

## Deployment on hostinger platform

We connect to the server.chessdevil.be server using ssh

The app is run from the /opt/app.bycco.be directory

It contains 4 subdirectories:

- frontend: where the `yarn generate` writes its code
- backend: where the python files are stored (subdir are src, .venv, libs)
- config: the deployment config files are stored (subdirs are secrets, data, trn)
- logs: containing the rotating logs

There is also a ~/workspace/bycco directory which is a clone of master branch and from which a poe script 
is deployed to fill the backend and the frontend of /opt/app.bycco.be path
