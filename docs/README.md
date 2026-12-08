# Baby Tools World

This repository contains the source code of the 'Baby Tools World' which is a simple full stack shop application written in Python using Django 6.
The project was developed for educational purposes only and therefore has no claim to feature completeness, or only minimal claims regarding application security, user experience, or design.

> [!NOTE]
> This project assumes you already know the Python programming language

## Table of Content


- [Prerequisites](#prerequisites)
- [Quickstart](#quickstart)
- [Project Structure](#project-structure)
- [Apps Overview](#apps-overview)
- [Feature: Product Tagging (Many-to-Many)](#-feature-product-tagging-many-to-many)
  - [Architecture & Key Benefits](#architecture--key-benefits)
  - [Implementation Example (`models.py`)](#implementation-example-modelspy)
- [Usage](#usage)
  - [Configuration](#configuration)
  - [Using the Tag modell](#using-the-tag-modell-)
  - [Running the linting tools](#running-the-linting-tools)
    - [When to run this](#when-to-run-this)
  - [Testing](#testing)
    - [Running test](#running-tests)
  - [Running with a WSGI Server](#running-with-a-wsgi-server)
  - [Seeding the application with data](#seeding-the-application-with-data)
  - [Containerization](../docs/Setup%20&%20testing/Containerisation.md)
  - [Testing](../docs/Setup%20&%20testing/testing.md)
  - [WSGI](../docs/Setup%20&%20testing/wsgi.md)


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
        - on Windows run: `../btw-venv/Scripts/activate`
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
- `../requirements.txt`: the project dependencies

### Apps Overview

The project is modularized into several apps:

- `products`: Manages product listings and categories
- `users`: Handles user authentication and registration.

Each app has its own `models.py`, `views.py`, `urls.py`, and `admin.py` files to encapsulate its functionality.

## 🏷️ Feature: Product Tagging (Many-to-Many)

The shop app uses a dedicated `Tag` model to flexibly label and organize products across different categories. This is implemented via a **Many-to-Many relationship (`ManyToManyField`)**, allowing a single product to have multiple tags while a single tag can be assigned to multiple products.

### Architecture & Key Benefits
* **Centralized Management:** Tags are stored once in the `Tag` model and can be updated or deleted globally.
* **Clean Database Structure:** Django automatically manages the n:m relationship using an intermediary join table, preventing data redundancy.
* **Filtering & Marketing:** Enables dynamic grouping of products for promotions, seasonal campaigns, or attributes (e.g., *"Sale"*, *"Bestseller"*, *"New Arrival"*) independent of their primary category.

### Implementation Example (`models.py`)

```python
class Tag(models.Model):
    """Tag model for products with ManyToMany relation in Product(models.Model)
    helps to tag, filter and organize products in a flexable way
    """
    name = models.CharField(max_length=50, unique=True, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name
```


## Usage

In this section you can read about the project a bit more in detail.

### Configuration

To configure the project, follow these steps:

1. Copy the example environment file to the `src` directory: `cp example.env src/.env`.
    - the file needs to be stored next to the manage.py file in order to function properly.
    Other locations might also work but there is no guarantee, and in last consequence you will need to update to project correspondingly.
2. Open your `../src/.env` and set the required environment variables:
    - `ALLOWED_HOSTS`: provide a list of comma-separated values for the allowed host configuration => Defaults to `'localhost,127.0.0.1,0.0.0.0,Server-IP'`
    - `DEBUG`: Set to `True` for development or `False` for production. Defaults to `True`


### Using the Tag modell 
* **Filter all products by a specific tag:**  
  
e.g. via HTML searchbar 

```html
<p id="id_tags_input" class="selector-filter">
    flex ==$0
    <label for="id_tags_input">
        <span class="help-tooltip search-label-icon"
              aria-label=" Type into the box to filter down the list of available tags"></span>
        ::after
    </label>
    <input type="text" placeholder="Filter" id="id_tags_input">
</p>

```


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

For more information about testing, refer to the testing documentation in this repository, see [testing documentation](Setup%20&%20testing/testing.md)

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

For more information about WSGI and its configuration, see the [wsgi documentation](Setup%20&%20testing/wsgi.md).

### Seeding the application with data

This section will guide you through the process of providing an initial seed to the application.

To initially seed the application you can run the management command `seed_db` to fill the database with some categories and testing products.

In order to run that command go to the directory, where your `manage.py` file is stored and run the following command:

```bash
python manage.py seed_db
```





