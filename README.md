# Joinup code test solution

## Contents

* [Prerequisites](#prerequisites)
* [Local development](#local-development)
* [Code test setup](#code-test-setup)
* [User management](#user-management)
* [E2E tests](#e2e-tests)
* [Code style](#code-style)
* [License](#license)
* [Versioning](#versioning)
* [Acknowledgments](#acknowledgments)


## Prerequisites

### Python

You can use [pyenv](https://github.com/pyenv/pyenv) to manage multiple Python interpreters. This project uses Python **v3.12.X**

[Pyenv command examples](https://github.com/pyenv/pyenv/blob/master/COMMANDS.md)

### Poetry

Before installing any dependencies, it is recommended to create a Python virtual environment first.

#### Install

```bash
python3 -m pip install -U poetry
```

[More info](https://python-poetry.org/docs/#installation)

#### Usage

* Activate the virualenv run: ``poetry shell``
* Deactivate virtualenv: ``exit``
* Install all dependencies: ``poetry install``
* Install only production dependencies: ``poetry install --only main``

### Docker

#### Install

Install Docker using this [guide](https://docs.docker.com/engine/install/).

### Compose plugin

Install Compose plugin using this [guide](https://docs.docker.com/compose/install/linux/)

#### Post-installation steps (optional)

It is recommended to add Docker to the sudoers group to be able to execute Docker commands without sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

## Local development

### Makefile

There is a ``Makefile`` with the following recipes that may help in your local development process:

```plaintext
* clean                          Remove all build, test, coverage and Python artifacts
* clean-build                    Remove build artifacts
* clean-pyc                      Remove Python file artifacts
* clean-test                     Remove test and coverage artifacts
* lint                           Analyze code with flake8
* coverage                       Code coverage
* test                           Run tests with pytest
* requirements                   Install requirements (main only)
* requirements-dev               Install all requirements
* docker-build                   Build Docker image for the API service
* docker-run                     Run Docker image for the API service
* start                          Run the complete service stack from docker-compose
* stop                           Stop the complete local stack from docker-compose
```

### Local environment setup

If you have installed ``pyenv``, you can install a new interpreter with this:

```bash
pyenv global 3.12
```

If everything goes well, then you can create a virtualenv in your root project folder:

```bash
python3 -m venv env
```

Activate it and install the required dependencies:

```bash
. env/bin/activate
python3 -m pip install --upgrade pip poetry
python3 -m poetry install --no-root
```

Then you can test your local environment setup with some ``make`` recipes like this:

```bash
make test
```

Or this:

```bash
make coverage
```

If there is no error then you're ready to go.

## Code test setup

There is a provided script to set up the local environment in ``docker-compose/0-init-local-env.sh`` script. Upon start using ``make start`` or launching the project with compose the following actions are executed:
* Gather all the static files for the admin console
* Create new migrations (if needed)
* Apply them to the database
* Load challenge data using fixtures in ``joinup/fixtures`` folder

If everything goes well then after start you will have the service up and running and can access to the admin console with the following user/passwd: ``joinup/codetest``

The answers to the questions in the requirements document are stored in [QUESTIONS.md](QUESTIONS) file.

## User management

In order to provide a process to protect the users data ownership for the sake of convenience there is a mocked user validation using ``Authentication`` header with tokens. The credentials are stored in ``AUTH_TOKENS`` settings.

Also, this test includes an example authentication backend for Keycloak and OIDC in ``authenticatin/backends.py`` using this [library](https://pypi.org/project/drf-keycloak-auth/)

## E2E tests

* Create a new user with client creation role permissions

```bash
curl --request POST \
  --url http://0.0.0.0:8000/api/<version>/signup/ \
  --header 'Authorization: Bearer joinup-code-test-token-1' \
  --header 'Content-Type: application/json' \
  --header 'User-Agent: insomnia/2023.5.8' \
  --data '{
    "first_name": "New",
    "last_name": "User",
    "email": "new_user@example.com",
    "phone": "+34666666666",
    "hobbies": "books"
}'
```


* Create a new user without a ``Authentication`` header:

```bash
curl --request POST \
  --url http://0.0.0.0:8000/api/<version>/signup/ \
  --header 'Content-Type: application/json' \
  --header 'User-Agent: insomnia/2023.5.8' \
  --data '{
    "first_name": "New",
    "last_name": "User",
    "email": "new_uasaad7@example.com",
    "phone": "+34666666666",
    "hobbies": "books"
}'
```

* Get user information with a registered user:

```bash
curl --request GET \
  --url http://0.0.0.0:8000/api/<version>/profile/ \
  --header 'Authorization: Bearer joinup-code-test-token-1' \
  --header 'User-Agent: insomnia/2023.5.8'
```

* Get user information with a non registered user:

```bash
curl --request GET \
  --url http://0.0.0.0:8000/api/<version>>/profile/ \
  --header 'Authorization: Bearer not-registered' \
  --header 'User-Agent: insomnia/2023.5.8'
```

**IMPORTANT**: ``<version>`` is a placeholder that needs to be fulfilled with ``v1.0.0`` for the syn versions and ``v1.1.0`` for the async one.

## Code style

* This project follows the PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience, there is an exception with the line length, extended to 120 characters. If this does not align with your code style standards, edit the ``setup.cfg`` file in the main project folder and remove the ``max-line-length`` line.

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.

## Versioning

We use [SemVer](http://semver.org/) for versioning. The project is configured with [bump2version](https://pypi.org/project/bump2version/). When you bump a version for this project the tool changes the versioning for the ``pyproject.toml`` files and the Kubernetes for the prod environment. Also it's configured to push a new commit and tag with the version. Check the config in ``.bumpversion.cfg`` file.

## Acknowledgments

* Open source community
* [License chooser](https://choosealicense.com/)
* [Open Sourcing a Python Project the Right Way](https://jeffknupp.com/blog/2013/08/16/open-sourcing-a-python-project-the-right-way/)
* [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
