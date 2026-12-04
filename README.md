# Baby Tools World

This repository contains the source code of the 'Baby Tools World' which is a simple full stack shop application written in Python using Django 6.
The project was developed for educational purposes only and therefore has no claim to feature completeness, or only minimal claims regarding application security, user experience, or design.

> [!NOTE]
> This project assumes you already know the Python programming language

## Prerequisites

In order to seamlessly interact with the repository and the software it contains you need to following tools preinstalled:

- Python Interpreter
- OCI-Compliant Container Engine (e.g. Podman, docker, etc.)
- Editor/IDE of your choice (VSC, PyCharm, etc.)

## Quickstart

In order to quickly get started with the project follow these steps:

1. fork the repository into your account
2. delete fork connection on the repository in your account 
   #when local  
3. create a virtual environment with `btw-venv`
    1. activate the virtual environment:
        - on Windows run: `btw-venv/Scripts/activate`
        - on MacOS/Linux run: `source btw-venv/bin/activate`
4. install the project dependencies with `pip install -r requirements.txt`
5. configure required application environment variables
    - `cp example.env .env`
6. go to the `src` directory via `cd src`
7. prepare the database (create and apply migrations)
   1. `python manage.py makemigrations`
   2. `python manage.py migrate`
8. start the application with `python manage.py runserver`
9. verify the application is running by visiting `localhost:8000`
10. create a superuser by running: `python manage.py createsuperuser`

## Project Structure

- `.gitlab`: GitLab specific project files
- `.github`: GitHub specific project files
- `src`: application source code, containing the django project, apps, and other files
- `requirements.txt`: the project dependencies

### Apps Overview

The project is modularized into several apps:

- `products`: Manages product listings and categories
- `users`: Handles user authentication and registration.

Each app has its own `models.py`, `views.py`, `urls.py`, and `admin.py` files to encapsulate its functionality.

## Usage

In this section you can read about the project a bit more in detail.

### Configuration

To configure the project, follow these steps:

1. Copy the example environment file to the `src` directory: `cp example.env src/.env`.
    - the file needs to be stored next to the manage.py file in order to function properly.
    Other locations might also work but there is no guarantee, and in last consequence you will need to update to project correspondingly.
2. Open your `src/.env` and set the required environment variables:
    - `ALLOWED_HOSTS`: provide a list of comma-separated values for the allowed host configuration => Defaults to `'localhost,127.0.0.1,0.0.0.0,Server-IP'`
    - `DEBUG`: Set to `True` for development or `False` for production. Defaults to `True`

### Running the linting tools

> [!tip]
> In order to run the routines below the required packages must be installed (done after running `pip install -r requirements.txt`).
>
> If you are using a virtual environment this also needs to be activated.

To run code-quality checks that check the code-style and formatting you can run the following commands in your terminal:

```bash
# to format the python code
black .
# to apply correct sorting for imports
isort .
```

#### When to run this

You should check the code-style before pushing the commits to the remote repository.
In case you forgot it and somehow violated a rule, the CI workflow will fail -> run linting, add changes, commit, push -> see if pipeline passes

> [!note]
> If a CI workflow fails, you should check the logs to find out where the workflow failed and what was the reason for this failure.

### Testing

This project contains tests for the corresponding apps in the respective packages.
Tests in Django can either be located in a `tests.py` file within a django-app, or you could also have a module named `tests` (essentially a folder with an `__init__.py` file).

> [!TIP]
> The django testrunner will by default discover tests by finding all Python files that contain the word `test` in their name, e.g. `test.py`, `test_model.py`, or similar.

Example Structure:

```console
baby-tool-world/src/products
├───management
├───migrations
├───templates
└───tests <-- this is the module
      ├───__init__.py
      ├───test_category_model.py <-- this is a test file
      └───test_category_model.py <-- this is a test file too
```

#### Running tests

To run the tests with the `django testrunner` you can use the following command:

- `python manage.py test`, you need to run this in the folder where `manage.py` lives -> `src`

For more information about testing, refer to the testing documentation in this repository, see [testing documentation](./docs/testing.md)

### Running with a WSGI Server

**WSGI** (Web Server Gateway Interface) is a specification that defines a standard interface between web servers and Python web applications or frameworks.
It acts as a bridge, allowing web servers to communicate with Python applications in a consistent manner.

In Django deployments, WSGI is used to serve the application in a production environment.
It enables the web server (e.g., Gunicorn, uWSGI, or Apache with mod_wsgi) to forward
requests to the Django application and return responses to the client. This ensures that
the application can handle HTTP requests efficiently and reliably in a scalable setup.

> `gunicorn` and `waitress` are similar tools and can be used for the same purpose,
> but sometimes running `gunicorn` on windows results in problems that can be circumvented by using `waitress` instead.
>
> See the following [quote](https://docs.gunicorn.org/en/stable/index.html) from the official gunicorn website:
>> Gunicorn ‘Green Unicorn’ is a Python WSGI HTTP Server for UNIX.

For more information about WSGI and its configuration, see the [wsgi documentation](./docs/wsgi.md).

### Seeding the application with data

This section will guide you through the process of providing an initial seed to the application.

To initially seed the application you can run the management command `seed_db` to fill the database with some categories and testing products.

In order to run that command go to the directory, where your `manage.py` file is stored and run the following command:

```bash
python manage.py seed_db
```

### Containerization

https://docs.docker.com/reference/cli/docker/context/

All commands are executed locally in **Windows PowerShell** (from the parent project folder `C:\DevSecOps_Projects\Docusaurus-J\BTW`).

---

## 1.Unlock the SSH key in the agent

After every PC restart, the SSH key must be unlocked once for the background service:
```powershell
ssh-add C:\Users\Users\.ssh\v-server_id_ed25519
```
---

## 2. Build the image on the virtual server

```powershell
docker --context V-Server build -t baby-tools-world:local -f baby-tools-world/Dockerfile baby-tools-world
```

---

## 3. Stop old container 

### Productive operation (background mode `-d` with auto-restart)
```powershell
# Remove old container (if present)
docker --context V-Server rm -f baby-tools-world
```

---

## 4. Superuser & database management

### Interactively create a new superuser
```powershell
docker --context V-Server exec -it baby-tools-world python manage.py createsuperuser
```
https://docs.docker.com/reference/cli/docker/container/exec/ 

### Display existing users in the database
```powershell
docker --context V-Server exec baby-tools-world python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); print([(u.username, u.is_superuser, u.is_active) for u in User.objects.all()])"
```

### Change the password of an existing superuser (e.g., `Admin`)
```powershell
docker --context V-Server exec -it baby-tools-world python manage.py changepassword Admin
```

---

## 5. Container control & monitoring (remote maintenance)
https://docs.docker.com/reference/cli/docker/context/use/

Docker context commands manage Docker daemon contexts:
| Action | Meaning |
| :- | :-|
|docker context create|create a context|
|docker context ls |list contexts|
|docker context show |show the current context|
|docker context use CONTEXT |set the default context|
|docker context inspect|display context details|
|docker context update |update a context|
|docker context rm |remove contexts|
|docker context export / import |export or import contexts|

For a single command, use the global flag: docker --context NAME ps.

| Action | PowerShell-Command |
| :-| :- |
|**stop container** | `docker --context V-Server stop baby-tools-world` |
|**start container after it was stopped** | `docker --context V-Server start baby-tools-world` | 
|**restart container** | `docker --context V-Server restart baby-tools-world` |
|**stop & delete container** | `docker --context V-Server rm -f baby-tools-world` |
|**show logs** | `docker --context V-Server logs baby-tools-world` |
|**watch live Logs** | `docker --context V-Server logs -f baby-tools-world` |
|**Check status of all container** | `docker --context V-Server ps -a` |



