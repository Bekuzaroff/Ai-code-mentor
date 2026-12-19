"""Seed course: Backend development with Python and Flask.

The returned dictionaries follow the same schema as the existing course seed:
BACKEND -> topics -> lessons -> exercise -> questions/tasks.
"""


def _lesson(name, desc, content, questions, tasks):
    """Build one lesson while keeping the database seed schema consistent."""
    return {
        "name": name,
        "desc": desc,
        "content": content.strip(),
        "exercise": {
            "questions": [
                {
                    "question": question,
                    "right_answer": answer,
                    "variants": variants,
                }
                for question, answer, variants in questions
            ],
            "tasks": [{"task": task} for task in tasks],
        },
    }


BACKEND = {
    "name": "Backend Developer with Python",
    "desc": (
        "A comprehensive path from Python fundamentals to production backend engineering. "
        "Build APIs with Flask and FastAPI, work with PostgreSQL, SQLAlchemy and Alembic, "
        "implement authentication and authorization, test services, use async Python, Redis "
        "and message queues, and deploy observable applications with Docker."
    ),
    "image_path": "server/img/logo/python.png",
    "image_name": "python.png",
    "topics": [
        {
            "name": "Python for Backend Development",
            "lessons": [
                _lesson(
                    "Functions, parameters and return values",
                    "Learn to split backend logic into reusable functions and pass data between program parts.",
                    """
                    A function is a named block of code that performs one task. Define it with `def`,
                    pass input values through parameters, and return a result with `return`. A function
                    without an explicit return statement returns `None`.

                    Parameters can be positional or named. Default values make an argument optional.
                    Use `*args` when a function accepts an arbitrary number of positional arguments and
                    `**kwargs` for arbitrary named arguments. Avoid mutable default values such as `[]`:
                    Python creates the default object once, so it can unexpectedly be shared between calls.

                    In a backend project, functions help separate responsibilities: one function can
                    validate input, another can query the database, and another can format a response.
                    Prefer small functions with clear names and predictable inputs and outputs.
                    """,
                    [
                        ("Which keyword sends a value back from a function?", "return", ["return", "yield", "break"]),
                        ("What does a function return when it has no return statement?", "None", ["0", "None", "False"]),
                    ],
                    [
                        "Write a function `calculate_total(price, quantity)` that returns the total cost. Add a default discount argument equal to 0 and apply it to the result.",
                        "Write a function that accepts any number of numeric positional arguments and returns their sum. Test it with zero, one and several arguments.",
                    ],
                ),
                _lesson(
                    "Collections and comprehensions",
                    "Choose suitable Python collections for request data and transform lists and dictionaries.",
                    """
                    Python provides several built-in collection types. A list is an ordered, mutable
                    sequence. A tuple is ordered but immutable. A set stores unique values and is useful
                    for membership checks. A dictionary stores key-value pairs and is commonly used to
                    represent structured data such as a parsed JSON object.

                    Lists support indexing and slicing. Dictionaries support lookup by key with square
                    brackets or the safer `get()` method when a key may be absent. Use `in` to check
                    whether a value or key exists. When iterating over a dictionary, use `items()` to
                    access both keys and values.

                    Comprehensions provide a compact way to create a collection from another iterable.
                    For example, `[user["name"] for user in users if user["active"]]` creates a list of
                    active users' names. Keep comprehensions readable; use a regular loop for complex
                    transformations.
                    """,
                    [
                        ("Which collection stores unique values?", "set", ["list", "set", "tuple"]),
                        ("Which dictionary method can return a fallback when a key is missing?", "get", ["append", "get", "add"]),
                    ],
                    [
                        "Given a list of dictionaries representing users, create a list containing only the email addresses of active users.",
                        "Count how many times each word occurs in a list of words. Store the result in a dictionary where the word is the key and its count is the value.",
                    ],
                ),
                _lesson(
                    "Exceptions and safe error handling",
                    "Understand exceptions and return useful errors instead of allowing unexpected failures.",
                    """
                    An exception represents an error that interrupts normal program execution. Common
                    examples include `ValueError` for an invalid value, `TypeError` for an operation on
                    an incompatible type, and `KeyError` when a dictionary key is missing.

                    Use `try` for code that may fail and `except` to handle specific expected exceptions.
                    Catch the narrowest useful exception rather than using a bare `except`, which can
                    hide programming errors. The `else` block runs when no exception occurred, while
                    `finally` runs whether an exception happened or not.

                    In a web application, malformed user input should produce a controlled client error,
                    while unexpected server failures should be logged and reported as a generic server
                    error. Do not expose stack traces, secrets, database credentials or internal paths
                    to API clients.
                    """,
                    [
                        ("Which block handles an exception?", "except", ["catch", "except", "finally"]),
                        ("Which block runs whether an exception occurred or not?", "finally", ["else", "finally", "raise"]),
                    ],
                    [
                        "Write a function that converts a string to an integer. Catch `ValueError` and return a clear validation message when the string is not a valid integer.",
                        "Create a small function that reads a value from a dictionary and raises a meaningful `ValueError` when the required key is missing.",
                    ],
                ),
                _lesson(
                    "Modules, packages and virtual environments",
                    "Organize Python code into modules and isolate project dependencies.",
                    """
                    A Python module is usually a `.py` file. A package groups related modules into a
                    directory. Imports let one part of an application reuse code from another part.
                    Prefer explicit imports and avoid circular imports, where two modules depend on
                    each other during initialization.

                    A virtual environment isolates the dependencies of one project from other Python
                    projects on the same machine. Create one with `python -m venv .venv`, activate it,
                    and install dependencies with `pip`. Record dependencies in a requirements file so
                    another developer can recreate the environment.

                    A backend project should have clear boundaries: routes or controllers handle HTTP,
                    services contain application logic, repositories or model modules handle data access,
                    and configuration is kept separate. The exact folder layout can vary, but each module
                    should have a focused responsibility.
                    """,
                    [
                        ("Which command creates a virtual environment named `.venv`?", "python -m venv .venv", ["python -m venv .venv", "pip install .venv", "python create .venv"]),
                        ("What is the usual extension of a Python module file?", ".py", [".js", ".py", ".sql"]),
                    ],
                    [
                        "Create a small package with separate modules for calculations and user validation. Import and call both functions from a main Python file.",
                        "Create a virtual environment, install Flask, and save the installed project dependencies to `requirements.txt`.",
                    ],
                ),
            ],
        },
        {
            "name": "Object-Oriented Programming and Code Design",
            "lessons": [
                _lesson(
                    "Classes, objects and constructors",
                    "Model application entities with Python classes and initialize their state correctly.",
                    """
                    A class describes the data and behavior that its objects share. An object is a
                    particular instance of a class. Define a class with `class`, and use `__init__` to
                    initialize instance attributes when an object is created. The first parameter of
                    an instance method is conventionally named `self` and refers to the current object.

                    Instance attributes belong to a particular object. Class attributes are shared by
                    instances unless an instance shadows them. Be careful with mutable class attributes:
                    a list declared on the class is shared, not copied for every object.

                    Backend applications often represent concepts such as users, products or orders as
                    objects. A class can also represent a service that coordinates a use case. Keep
                    database models and business services conceptually distinct as an application grows.
                    """,
                    [
                        ("Which method initializes a newly created instance?", "__init__", ["__new__", "__init__", "__main__"]),
                        ("What does `self` refer to in an instance method?", "The current object", ["The parent class", "The current object", "The Python interpreter"]),
                    ],
                    [
                        "Create a `User` class with `name` and `email` attributes. Add a method that returns a readable description of the user.",
                        "Create two instances of the class and demonstrate that changing an instance attribute on one object does not change the other object.",
                    ],
                ),
                _lesson(
                    "Encapsulation, properties and dataclasses",
                    "Control access to object data and reduce boilerplate in data-focused classes.",
                    """
                    Encapsulation means keeping an object's state and the rules for changing it together.
                    Python does not enforce private fields in the same way as some languages. A leading
                    underscore, as in `_email`, communicates that an attribute is intended for internal
                    use. A double leading underscore triggers name mangling, but it is not a security
                    mechanism.

                    A property allows attribute-style access while running validation or calculated logic.
                    Use `@property` for a getter and `@name.setter` for a controlled update. This is
                    useful when a field must always satisfy a rule, such as a price never being negative.

                    The `dataclasses` module can generate common methods such as `__init__` and `__repr__`.
                    Dataclasses are useful for simple data containers, but business rules and persistence
                    behavior should not be added indiscriminately to every data class.
                    """,
                    [
                        ("Which decorator defines a property getter?", "@property", ["@staticmethod", "@property", "@classmethod"]),
                        ("Which standard-library module provides the `@dataclass` decorator?", "dataclasses", ["collections", "dataclasses", "itertools"]),
                    ],
                    [
                        "Create a `Product` class with a private-by-convention `_price` attribute and a `price` property. Reject negative prices in the setter.",
                        "Create a dataclass named `CreateUserRequest` with `name` and `email` fields.",
                    ],
                ),
                _lesson(
                    "Inheritance and composition",
                    "Reuse behavior responsibly and understand when composition is a better choice than inheritance.",
                    """
                    Inheritance allows a class to extend or specialize another class. A child class can
                    reuse parent behavior and override methods. Use `super()` to call a parent
                    implementation when appropriate. Inheritance is useful for a genuine "is-a"
                    relationship, not merely to avoid writing a few lines of code.

                    Composition builds a larger object from smaller objects. For example, an order
                    service can use a payment gateway and an order repository without inheriting from
                    either one. Composition usually makes dependencies easier to replace in tests and
                    avoids deep class hierarchies.

                    Backend services often benefit from depending on small interfaces or clearly defined
                    methods rather than concrete implementation details. This makes it possible to swap
                    a real database repository for a fake implementation during testing.
                    """,
                    [
                        ("Which function is commonly used to call a parent implementation?", "super()", ["parent()", "super()", "base()"]),
                        ("Which approach combines objects to provide behavior?", "Composition", ["Composition", "Recursion", "Casting"]),
                    ],
                    [
                        "Create a base `NotificationSender` class and two implementations for email and SMS. Override a `send()` method in each implementation.",
                        "Create a `ReportService` that receives a repository object through its constructor instead of creating the repository internally.",
                    ],
                ),
                _lesson(
                    "SOLID principles and service layers",
                    "Learn practical design principles for keeping a backend project maintainable.",
                    """
                    SOLID is a group of five object-oriented design principles. The Single Responsibility
                    Principle encourages a module to have one focused reason to change. The Open/Closed
                    Principle favors extending behavior without repeatedly modifying stable code. The
                    Liskov Substitution Principle says that implementations should remain usable wherever
                    their base abstraction is expected.

                    The Interface Segregation Principle favors small, focused interfaces. The Dependency
                    Inversion Principle encourages high-level business logic to depend on abstractions
                    rather than hard-coded low-level details. In Python, these ideas can be applied with
                    protocols, simple interfaces, constructor injection and small functions.

                    A typical backend request may pass through a route, a service and a repository. The
                    route translates HTTP input into application input. The service applies business
                    rules. The repository reads or writes data. This separation is not mandatory for every
                    tiny application, but it becomes valuable as features and tests grow.
                    """,
                    [
                        ("Which SOLID principle focuses a module on one main responsibility?", "Single Responsibility Principle", ["Single Responsibility Principle", "Open/Closed Principle", "Dependency Inversion Principle"]),
                        ("Which layer should normally contain core business rules?", "Service layer", ["Template layer", "Service layer", "Static files layer"]),
                    ],
                    [
                        "Refactor a function that validates a user, writes to a database and formats an HTTP response into separate validation, service and route responsibilities.",
                        "Make a service accept a repository through its constructor so that a test can pass a fake repository.",
                    ],
                ),
            ],
        },
        {
            "name": "Web, HTTP and REST API Fundamentals",
            "lessons": [
                _lesson(
                    "How the web works: clients, servers and requests",
                    "Understand the roles of a browser, backend server, network and URL.",
                    """
                    A client is a program that requests a resource or action. A server receives the
                    request, performs work and sends a response. A browser is one kind of client; a
                    mobile application or another backend service can also call an API.

                    A URL identifies a resource location. Its parts can include a scheme such as `https`,
                    a host name, a port, a path and a query string. DNS translates a domain name into an
                    IP address. The client then establishes a network connection to the server. HTTPS
                    uses TLS to protect data in transit and authenticate the server.

                    The backend should not assume that requests come only from its own frontend. API
                    endpoints can be called by scripts, mobile clients and other services. Validate every
                    request on the server and enforce authentication and authorization where required.
                    """,
                    [
                        ("What system translates a domain name into an IP address?", "DNS", ["HTTP", "DNS", "SQL"]),
                        ("What does HTTPS add to HTTP?", "TLS protection for the connection", ["Database storage", "TLS protection for the connection", "Automatic authentication of every user"]),
                    ],
                    [
                        "Take a URL such as `https://example.com:8443/api/users?page=2` and identify its scheme, host, port, path and query string.",
                        "Draw or describe the request flow from a browser to a Flask route and back to the browser.",
                    ],
                ),
                _lesson(
                    "HTTP methods, status codes and headers",
                    "Use HTTP methods and status codes to communicate API behavior clearly.",
                    """
                    HTTP is a request-response protocol. A request contains a method, path, headers and
                    optionally a body. The response contains a status code, headers and optionally a body.
                    Headers carry metadata such as content type, authorization information and caching
                    instructions.

                    GET normally retrieves data. POST commonly creates a resource or triggers an action.
                    PUT generally replaces a resource, PATCH partially updates it, and DELETE removes it.
                    Methods should be used consistently so that API clients can predict behavior.

                    Status codes describe the outcome. `200 OK` indicates success, `201 Created` indicates
                    successful resource creation, `204 No Content` indicates success without a response
                    body, `400 Bad Request` indicates invalid input, `401 Unauthorized` means valid
                    authentication is missing, `403 Forbidden` means access is not allowed, `404 Not Found`
                    means the resource does not exist, and `500 Internal Server Error` indicates an
                    unexpected server problem.
                    """,
                    [
                        ("Which HTTP method is commonly used to retrieve a resource?", "GET", ["GET", "POST", "DELETE"]),
                        ("Which status code commonly indicates successful resource creation?", "201", ["200", "201", "404"]),
                    ],
                    [
                        "Design the method and expected status code for listing products, creating a product, partially updating it and deleting it.",
                        "Write down suitable status codes for invalid JSON, missing authentication, insufficient permissions and an unexpected server exception.",
                    ],
                ),
                _lesson(
                    "REST API resource design",
                    "Design predictable endpoints around resources instead of exposing implementation details.",
                    """
                    REST is an architectural style for networked applications. In a typical REST API,
                    resources are addressed by URLs and manipulated with HTTP methods. Use nouns for
                    resource paths, such as `/users` and `/orders`, rather than verbs such as
                    `/getUsers`.

                    A collection endpoint may be `/api/users`, while a particular user may be
                    `/api/users/42`. Nested routes can represent a meaningful relationship, for example
                    `/api/users/42/orders`. Avoid deeply nested paths when they make the API difficult to
                    use.

                    Collections often need pagination, filtering and sorting. Query parameters are a
                    common place for these options, such as `/api/users?page=2&limit=20`. Return a
                    consistent response format and document the expected request body, response body,
                    status codes and possible errors.
                    """,
                    [
                        ("Which endpoint style is more resource-oriented?", "/api/products/12", ["/getProduct?id=12", "/api/products/12", "/runProductQuery/12"]),
                        ("Where are pagination parameters commonly placed?", "Query string", ["URL fragment", "Query string", "HTTP method"]),
                    ],
                    [
                        "Design REST endpoints for a task manager: list tasks, get one task, create a task, update a task and delete a task.",
                        "Choose a consistent JSON response format for a successful request and for a validation error. Include an example of each.",
                    ],
                ),
                _lesson(
                    "JSON, cookies, CORS and API clients",
                    "Understand common data formats, browser-origin rules and request metadata.",
                    """
                    JSON is a text format commonly used to exchange structured data between a frontend
                    and a backend. It supports objects, arrays, strings, numbers, booleans and `null`.
                    In Python, the built-in `json` module can serialize Python values to JSON and parse
                    JSON text back into Python values. Flask can also parse JSON request bodies.

                    Cookies are small pieces of data that a browser stores and sends with matching
                    requests. They are often used for session identifiers. Security-sensitive cookies
                    should be configured with appropriate `HttpOnly`, `Secure` and `SameSite` attributes.

                    CORS is a browser security mechanism that controls whether frontend JavaScript from
                    one origin may read a response from another origin. An origin is defined by scheme,
                    host and port. CORS is not authentication: a server must still verify identity and
                    permissions. A preflight request uses the OPTIONS method to ask whether a cross-origin
                    request is allowed.
                    """,
                    [
                        ("Which header commonly declares that a request body contains JSON?", "Content-Type: application/json", ["Accept: text/html", "Content-Type: application/json", "Authorization: JSON"]),
                        ("Does CORS replace server-side authentication?", "No", ["Yes", "No", "Only for POST requests"]),
                    ],
                    [
                        "Use Python's `json` module to serialize a dictionary containing a user's name and active status, then parse the resulting JSON string.",
                        "Explain why a browser may send an OPTIONS preflight request before a cross-origin POST request that includes an Authorization header.",
                    ],
                ),
            ],
        },
        {
            "name": "Building APIs with Flask",
            "lessons": [
                _lesson(
                    "Your first Flask application and routes",
                    "Create a Flask application and map HTTP requests to Python functions.",
                    """
                    Flask is a lightweight Python web framework. Create an application with `Flask(__name__)`
                    and register routes with decorators such as `@app.get("/health")` or
                    `@app.route("/items", methods=["GET"])`. The function connected to a route is often
                    called a view function or route handler.

                    A route can contain path parameters, for example `/users/<int:user_id>`. Flask
                    converts the value to the declared type and passes it to the handler. Keep route
                    handlers focused on HTTP concerns and move substantial business logic into separate
                    functions or services.

                    Run the development server locally while building the application. The built-in
                    development server and debugger are not intended for public production deployment.
                    A production application should run behind a suitable WSGI server and be configured
                    for its environment.
                    """,
                    [
                        ("Which class creates a Flask application?", "Flask", ["Flask", "Blueprint", "Request"]),
                        ("Which decorator can register a GET route?", "@app.get", ["@app.select", "@app.get", "@app.model"]),
                    ],
                    [
                        "Create a Flask application with `GET /health` that returns JSON containing `status: ok`.",
                        "Create `GET /users/<int:user_id>` and return the received ID in a JSON response.",
                    ],
                ),
                _lesson(
                    "Reading requests and creating responses",
                    "Parse query parameters and JSON bodies, then return structured HTTP responses.",
                    """
                    Flask exposes the current request through `flask.request`. Query parameters are
                    available through `request.args`, form fields through `request.form`, headers through
                    `request.headers`, and a JSON request body can be parsed with `request.get_json()`.
                    Choose the source that matches the API contract rather than accepting data from
                    arbitrary places.

                    A route can return a dictionary or list and Flask will serialize it as JSON in modern
                    Flask versions. `jsonify()` is also commonly used to create a JSON response. Use
                    `make_response()` or a returned tuple when you need to set a status code or headers.
                    For example, a successful creation request should normally return status 201.

                    Validate input before using it. Check required fields, types, lengths and allowed
                    values. Return a clear 4xx response for invalid client input instead of allowing a
                    database or Python exception to become an unexplained 500 response.
                    """,
                    [
                        ("Where does Flask expose query-string parameters?", "request.args", ["request.json", "request.args", "request.cookies"]),
                        ("Which status code is appropriate after successfully creating a resource?", "201", ["201", "401", "503"]),
                    ],
                    [
                        "Create `POST /users` that reads JSON with `name` and `email`, validates that both are present, and returns the created data with status 201.",
                        "Create `GET /search` that accepts a `q` query parameter and returns a 400 response when it is missing or empty.",
                    ],
                ),
                _lesson(
                    "Blueprints and application structure",
                    "Split a growing Flask application into independent route groups.",
                    """
                    A Flask Blueprint groups related routes and other application behavior. It does not
                    create a separate application; it is registered on an application instance. Blueprints
                    help organize a project into areas such as authentication, users, courses and admin
                    endpoints.

                    A common project structure separates application creation, routes, services, models
                    and configuration. An application factory such as `create_app()` creates and
                    configures the Flask instance. This makes it easier to create different app
                    configurations for development and tests.

                    Register a blueprint with `app.register_blueprint()`. A URL prefix such as `/api/users`
                    can be assigned at registration time. Avoid importing the global app into every
                    module, because that can create circular imports and make tests harder to isolate.
                    """,
                    [
                        ("What does a Flask Blueprint help organize?", "Related routes and application behavior", ["Database rows", "Related routes and application behavior", "Python packages from pip"]),
                        ("Which method registers a Blueprint on an app?", "register_blueprint()", ["register_blueprint()", "add_model()", "create_route()"]),
                    ],
                    [
                        "Create an `auth` Blueprint with a `GET /login` route and register it in an application factory.",
                        "Move two related routes into a separate Blueprint and register them under the `/api` URL prefix.",
                    ],
                ),
                _lesson(
                    "Configuration, environment variables and error handlers",
                    "Keep secrets out of source code and handle API errors consistently.",
                    """
                    Applications need different settings in development, testing and production. Flask
                    configuration is available through `app.config`. Environment variables are a common
                    way to provide deployment-specific values such as a database URL or secret key.
                    Read them at startup and validate that required settings exist.

                    Never commit real passwords, API keys or production secret keys to source control.
                    Use a local environment file for development only when it is excluded from version
                    control, and use the deployment platform's secret management for production.

                    Flask supports error handlers registered with `@app.errorhandler`. Use them to return
                    a consistent JSON structure for known errors. Log unexpected exceptions with enough
                    context for debugging, but do not send internal exception details to the client.
                    """,
                    [
                        ("Where should production database credentials normally come from?", "Environment or secret configuration", ["Hard-coded Python source", "Environment or secret configuration", "A public frontend file"]),
                        ("Which Flask decorator registers an error handler?", "@app.errorhandler", ["@app.errorhandler", "@app.database", "@app.request"]),
                    ],
                    [
                        "Load a Flask secret key and database URL from environment variables. Make application startup fail clearly if a required value is missing.",
                        "Create a global handler for 404 errors that returns JSON with `status` and `message` fields.",
                    ],
                ),
                _lesson(
                    "Decorators and request middleware patterns",
                    "Use decorators to share cross-cutting behavior such as authentication and access checks.",
                    """
                    A decorator is a callable that wraps another function and can add behavior before or
                    after the wrapped function runs. In Python, the `@decorator` syntax applies a
                    decorator when a function is defined. The `functools.wraps` helper preserves useful
                    metadata from the original function.

                    In a Flask API, a decorator can check an access token, load the current user and pass
                    the user ID into a protected route. The decorator must handle missing or malformed
                    authorization headers safely. It should reject an unauthenticated request with 401
                    and avoid calling the protected function when authentication fails.

                    Be careful with function signatures. If a decorator injects `user_id`, the wrapped
                    route must accept that argument. Apply authentication logic once at the appropriate
                    layer; wrapping both a route and an inner function with the same decorator can cause
                    duplicated checks or argument errors.
                    """,
                    [
                        ("Which standard-library helper preserves wrapped function metadata?", "functools.wraps", ["functools.wraps", "itertools.chain", "json.dumps"]),
                        ("What status code is commonly returned when authentication is missing?", "401", ["200", "401", "500"]),
                    ],
                    [
                        "Write a decorator that prints a message before calling a function, and use `functools.wraps` to preserve the original function metadata.",
                        "Sketch or implement a Flask authentication decorator that reads a Bearer token and returns a 401 response when the header is absent or invalid.",
                    ],
                ),
            ],
        },
        {
            "name": "SQL and PostgreSQL",
            "lessons": [
                _lesson(
                    "Relational databases, tables and constraints",
                    "Understand relational data, primary keys, foreign keys and data integrity.",
                    """
                    A relational database stores data in tables. A table contains rows and columns. Each
                    row represents one record, while each column has a defined type. A primary key
                    uniquely identifies a row. A foreign key references a key in another table and
                    expresses a relationship between records.

                    Constraints protect data integrity. `NOT NULL` requires a value, `UNIQUE` prevents
                    duplicate values in a column or column combination, `CHECK` enforces a condition,
                    and foreign-key constraints prevent invalid references. Use database constraints in
                    addition to application validation because data can be written by multiple code paths.

                    Good schema design starts with the entities and relationships in the domain. For
                    example, a user can own many courses, while each course can have many lessons. The
                    relationship structure determines where foreign keys should be placed.
                    """,
                    [
                        ("What uniquely identifies a row in a table?", "Primary key", ["Foreign key", "Primary key", "Index name"]),
                        ("Which constraint prevents duplicate values?", "UNIQUE", ["CHECK", "UNIQUE", "DEFAULT"]),
                    ],
                    [
                        "Design SQL tables for users and courses. Add primary keys and a foreign key showing which user created each course.",
                        "Add a unique constraint for user email and a check constraint that prevents a negative course price.",
                    ],
                ),
                _lesson(
                    "SQL queries: SELECT, INSERT, UPDATE and DELETE",
                    "Perform the basic database operations used by backend endpoints.",
                    """
                    SQL is used to communicate with relational databases. `SELECT` reads rows,
                    `INSERT` adds rows, `UPDATE` changes existing rows and `DELETE` removes rows.
                    Use `WHERE` to limit which rows are affected. Without a correct WHERE clause, an
                    UPDATE or DELETE can change or remove every row in a table.

                    `ORDER BY` sorts results, while `LIMIT` restricts the number of returned rows.
                    `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` are aggregate functions. `GROUP BY` groups
                    rows so aggregate values can be calculated per category.

                    Never build SQL by concatenating untrusted user input into a query string. Use
                    parameterized queries or an ORM that binds values safely. This prevents user input
                    from being interpreted as executable SQL.
                    """,
                    [
                        ("Which SQL clause filters rows?", "WHERE", ["ORDER BY", "WHERE", "VALUES"]),
                        ("Which SQL command changes existing rows?", "UPDATE", ["INSERT", "UPDATE", "CREATE"]),
                    ],
                    [
                        "Write SQL queries to list all active users, find a user by ID, insert a new user and update a user's display name.",
                        "Write a query that returns the newest 10 courses first. Make sure the ordering is explicit.",
                    ],
                ),
                _lesson(
                    "JOINs, relationships and aggregation",
                    "Combine related tables and summarize data with SQL queries.",
                    """
                    A JOIN combines rows from related tables. `INNER JOIN` returns rows that match on both
                    sides. `LEFT JOIN` returns every row from the left table and matching rows from the
                    right table; when there is no match, right-side columns contain NULL.

                    A join condition usually compares a primary key with a foreign key. For example,
                    joining users to courses through `courses.user_id = users.id` can return each course
                    together with its creator's information. Choose columns explicitly instead of
                    selecting everything when the result is used by an API.

                    Aggregation with `GROUP BY` can calculate counts or sums per user, category or month.
                    `HAVING` filters groups after aggregation, while `WHERE` filters individual rows
                    before grouping. Understanding this difference is important when creating reports.
                    """,
                    [
                        ("Which JOIN keeps all rows from the left table?", "LEFT JOIN", ["INNER JOIN", "LEFT JOIN", "CROSS JOIN"]),
                        ("Which clause filters grouped aggregate results?", "HAVING", ["WHERE", "HAVING", "LIMIT"]),
                    ],
                    [
                        "Write a query that lists each course together with the name of the user who created it.",
                        "Write a query that counts courses per user and returns only users who have created at least two courses.",
                    ],
                ),
                _lesson(
                    "Transactions, indexes and query performance",
                    "Protect multi-step updates and learn the basics of database performance.",
                    """
                    A transaction groups database operations into one logical unit. A transaction should
                    either commit all intended changes or roll them back if something fails. ACID describes
                    four important properties: atomicity, consistency, isolation and durability.

                    Indexes help a database find rows without scanning an entire table in many cases.
                    They can speed up filtering, joins and sorting, but they consume storage and add work
                    to INSERT, UPDATE and DELETE operations. Add indexes based on real query patterns,
                    then inspect query plans rather than indexing every column blindly.

                    Database performance also depends on query shape, returned row count, network round
                    trips and application behavior. Pagination, selecting only required columns and
                    avoiding repeated queries inside loops are practical improvements.
                    """,
                    [
                        ("Which transaction operation confirms changes?", "COMMIT", ["ROLLBACK", "COMMIT", "DROP"]),
                        ("What is a common purpose of a database index?", "Speed up data lookup", ["Encrypt every row", "Speed up data lookup", "Replace primary keys"]),
                    ],
                    [
                        "Write a transaction that creates an order and its order items. Ensure that a failure while inserting an item rolls back the entire operation.",
                        "Choose columns to index for an endpoint that frequently searches users by email and explain why those indexes may help.",
                    ],
                ),
            ],
        },
        {
            "name": "SQLAlchemy and Database Migrations",
            "lessons": [
                _lesson(
                    "SQLAlchemy models and database columns",
                    "Map Python classes to relational tables using SQLAlchemy ORM.",
                    """
                    SQLAlchemy is a Python toolkit for working with relational databases. Its ORM maps
                    Python classes to database tables and object attributes to columns. A model typically
                    declares a primary key, column types, nullability and constraints. The exact mapping
                    syntax depends on the SQLAlchemy version; modern projects commonly use the 2.x
                    declarative style with `Mapped` and `mapped_column`.

                    Models describe the persistent structure of data, but they do not automatically
                    replace API validation or business rules. A database column may be non-null while an
                    incoming request still needs a friendly validation error before an insert is tried.

                    Keep connection configuration outside model definitions. Build the engine and session
                    configuration in a dedicated database module, and ensure the application manages
                    sessions for each request or unit of work.
                    """,
                    [
                        ("What does an SQLAlchemy ORM model usually represent?", "A database table", ["An HTTP header", "A database table", "A Docker image"]),
                        ("Which field is commonly used as a unique row identifier?", "Primary key", ["Primary key", "Description", "Timestamp format"]),
                    ],
                    [
                        "Create a SQLAlchemy `User` model with an integer primary key, a required name and a unique email column.",
                        "Configure a database engine using a connection URL loaded from an environment variable.",
                    ],
                ),
                _lesson(
                    "Sessions, queries and CRUD operations with SQLAlchemy",
                    "Create, read, update and delete database records through ORM sessions.",
                    """
                    A SQLAlchemy Session manages a unit of work. It tracks objects, coordinates database
                    operations and provides a transaction boundary. Add new objects with `session.add()`,
                    retrieve records with a query or the modern `select()` API, and persist changes with
                    `session.commit()`.

                    If an operation fails during a transaction, call `session.rollback()` before reusing
                    the session. A session should have a clear lifecycle and should not be shared
                    indiscriminately across unrelated requests or concurrent tasks. In a web application,
                    a common pattern is one session per request or unit of work.

                    Keep database access predictable. Avoid committing after every tiny field assignment
                    when several changes belong to one business operation. Commit at the service or unit
                    of work boundary that owns the transaction.
                    """,
                    [
                        ("Which method adds a new object to a Session?", "session.add()", ["session.push()", "session.add()", "session.route()"]),
                        ("Which method undoes the current uncommitted transaction after a failure?", "session.rollback()", ["session.delete()", "session.rollback()", "session.refresh()"]),
                    ],
                    [
                        "Implement a function that creates a user, adds it to a SQLAlchemy session and commits the transaction.",
                        "Implement a function that finds a user by ID and returns `None` when no matching user exists.",
                    ],
                ),
                _lesson(
                    "One-to-many and many-to-many relationships",
                    "Represent relationships between database entities with foreign keys and ORM relationships.",
                    """
                    In a one-to-many relationship, one parent row can be related to many child rows. For
                    example, one user can create many courses. The child table normally contains a
                    foreign key pointing to the parent. In SQLAlchemy, `relationship()` provides an
                    object-oriented way to navigate between related model instances.

                    A many-to-many relationship connects many rows on both sides. It is commonly
                    represented by an association table containing foreign keys to each related table.
                    For example, students and courses can be linked through an enrollment table. The
                    association table can also contain extra fields such as enrollment date or status.

                    Relationship loading strategy affects performance. Lazy loading can trigger extra
                    SQL queries when related attributes are accessed. Eager loading can fetch related
                    data in fewer round trips. Watch for the N+1 query problem when serializing lists of
                    objects with relationships.
                    """,
                    [
                        ("Where is the foreign key commonly stored in a one-to-many relationship?", "In the many-side table", ["In the many-side table", "Only in the parent table", "Outside the database"]),
                        ("What does the N+1 problem describe?", "Many extra queries caused by loading related data repeatedly", ["A syntax error in SQL", "Many extra queries caused by loading related data repeatedly", "A limit of eleven database tables"]),
                    ],
                    [
                        "Create `User` and `Course` models with a one-to-many relationship: one user can own multiple courses.",
                        "Design an enrollment association table connecting students and courses. Include an enrollment date column.",
                    ],
                ),
                _lesson(
                    "Database migrations with Alembic",
                    "Evolve database schemas safely as application models change.",
                    """
                    A migration is a versioned description of a database schema change. When an
                    application adds a field, creates a table or changes a constraint, the database
                    schema must be updated in a controlled way. Alembic is a migration tool commonly
                    used with SQLAlchemy.

                    A migration contains an `upgrade()` operation and usually a corresponding
                    `downgrade()` operation. The upgrade applies the change; the downgrade attempts to
                    reverse it. Some data migrations are not perfectly reversible, so review generated
                    migration scripts instead of applying them blindly.

                    Migrations should be committed to version control and applied consistently in each
                    environment. Avoid relying on automatic table creation as the long-term schema
                    management strategy for a real application. Test migrations against a disposable
                    database before deploying them to production.
                    """,
                    [
                        ("Which tool is commonly used for SQLAlchemy migrations?", "Alembic", ["Alembic", "Flask-CORS", "Gunicorn"]),
                        ("Which migration function applies a schema change?", "upgrade()", ["rollback_all()", "upgrade()", "select()"]),
                    ],
                    [
                        "Initialize Alembic in a SQLAlchemy project and create a migration that adds a `created_at` column to a model's table.",
                        "Review a generated migration and describe what its `upgrade()` and `downgrade()` functions do.",
                    ],
                ),
            ],
        },
        {
            "name": "Authentication, Authorization and Security",
            "lessons": [
                _lesson(
                    "Password hashing and secure registration",
                    "Store passwords safely and validate registration data.",
                    """
                    A password must never be stored as plain text. Store a password hash produced by a
                    password-hashing algorithm designed for this purpose. Password hashing algorithms
                    use a salt and are intentionally expensive to make large-scale guessing more costly.
                    Suitable choices include Argon2id, bcrypt and scrypt through maintained libraries.

                    A secure registration flow validates the request, checks whether the account already
                    exists, hashes the password and stores the hash. During login, verify the submitted
                    password against the stored hash using the library's verification function. Do not
                    compare raw passwords or attempt to decrypt password hashes.

                    Also consider rate limiting, email verification, password reset flows and safe error
                    messages. Avoid revealing whether a particular email address is registered when that
                    information could be abused.
                    """,
                    [
                        ("Should an application store a user's raw password?", "No", ["Yes", "No", "Only for test accounts"]),
                        ("What is the purpose of a password salt?", "Make password hashes harder to precompute and compare across users", ["Compress the password", "Make password hashes harder to precompute and compare across users", "Allow the password to be decrypted"]),
                    ],
                    [
                        "Implement registration logic that validates input, hashes a password with a maintained password-hashing library and stores only the resulting hash.",
                        "Implement login verification using the library's password verification function. Never log the submitted password.",
                    ],
                ),
                _lesson(
                    "Sessions and JSON Web Tokens",
                    "Understand common authentication approaches and the trade-offs of token-based authentication.",
                    """
                    Authentication answers the question "who is making this request?" A traditional
                    session-based system stores session state on the server and gives the browser a
                    session identifier, often in a cookie. The browser sends that cookie with subsequent
                    requests.

                    A JSON Web Token (JWT) is a signed token containing claims such as a subject identifier
                    and an expiration time. A server can verify the signature and claims without looking
                    up a server-side session for every request. A signed JWT is not automatically
                    encrypted: its payload should not contain secrets because it can usually be decoded.

                    Validate the signature, allowed algorithm, issuer and audience where applicable, and
                    expiration. Use short-lived access tokens and a carefully designed refresh-token flow
                    when needed. Store tokens in a way that matches the application's threat model; browser
                    storage choices involve trade-offs such as XSS and CSRF exposure.
                    """,
                    [
                        ("Does a signed JWT necessarily hide its payload?", "No", ["Yes", "No", "Only when it contains an expiration"]),
                        ("Which claim commonly identifies the token subject?", "sub", ["sub", "typ", "alg"]),
                    ],
                    [
                        "Create a login endpoint that issues a short-lived access token after successful password verification. Include a user ID in the subject claim.",
                        "Write middleware or a decorator that verifies a token's signature and expiration before allowing access to a protected route.",
                    ],
                ),
                _lesson(
                    "Authorization, roles and ownership checks",
                    "Prevent authenticated users from accessing resources they do not have permission to use.",
                    """
                    Authentication and authorization are different. Authentication identifies the user;
                    authorization determines what that user may do. A user can be correctly authenticated
                    and still lack permission to update a particular course or view another user's data.

                    Role-based access control assigns permissions through roles such as admin, teacher or
                    student. Resource ownership checks are also important: for example, a user may update
                    a course only when they own it or have an administrative permission. Do not trust a
                    user ID supplied by the frontend as proof of identity. Derive the current user from
                    the verified authentication context.

                    Check permissions on the server for every protected operation. Hiding a button in the
                    frontend improves the interface but is not a security boundary. Return 403 when the
                    user is authenticated but not allowed to perform the action.
                    """,
                    [
                        ("What does authorization determine?", "What an authenticated user is allowed to do", ["The user's password", "What an authenticated user is allowed to do", "The server's IP address"]),
                        ("Which status code commonly represents insufficient permission?", "403", ["401", "403", "201"]),
                    ],
                    [
                        "Implement a rule that allows a user to edit a course only when the authenticated user's ID matches the course owner's ID.",
                        "Add an admin-only endpoint and ensure that a normal authenticated user receives 403 rather than being allowed through.",
                    ],
                ),
                _lesson(
                    "Common API vulnerabilities and secure input handling",
                    "Recognize common backend security risks and apply defensive coding practices.",
                    """
                    SQL injection happens when untrusted input is interpreted as part of a SQL statement.
                    Use parameterized queries or ORM binding rather than string concatenation. Cross-site
                    scripting (XSS) occurs when untrusted content is executed as script in a user's
                    browser; encode output appropriately and avoid unsafe HTML rendering.

                    Cross-site request forgery (CSRF) can cause a browser to send an unwanted authenticated
                    request. It is particularly relevant when authentication relies on automatically sent
                    cookies. Use suitable CSRF defenses for cookie-based flows and configure cookie
                    attributes appropriately. CORS does not protect an API from unauthorized requests.

                    Validate input on the server, limit payload sizes, avoid exposing secrets in logs,
                    keep dependencies updated and return generic messages for unexpected errors. Apply
                    least privilege to database accounts and deployment credentials.
                    """,
                    [
                        ("What is the primary defense against SQL injection?", "Parameterized queries", ["String concatenation", "Parameterized queries", "Disabling HTTP GET"]),
                        ("Does enabling CORS make an API authenticated?", "No", ["Yes", "No", "Only when using JWT"]),
                    ],
                    [
                        "Find a SQL query built through string concatenation and rewrite it using bound parameters or SQLAlchemy query expressions.",
                        "Create a security checklist for a user-registration endpoint covering validation, password storage, rate limiting, error responses and logging.",
                    ],
                ),
            ],
        },
        {
            "name": "Testing and API Quality",
            "lessons": [
                _lesson(
                    "Unit testing with pytest",
                    "Write small automated tests for Python functions and business logic.",
                    """
                    A unit test checks a small piece of code in isolation. Pytest discovers tests in files
                    commonly named `test_*.py` or `*_test.py`, and test functions commonly start with
                    `test_`. Use plain `assert` statements to express expected behavior.

                    A useful test checks normal input, boundary values and invalid input. Tests should be
                    deterministic: they should not depend on execution order, current network state or
                    an uncontrolled production database. Keep setup small and make failures easy to
                    understand.

                    Pytest fixtures provide reusable setup and dependencies for tests. A fixture can
                    create test data, provide a temporary database or build a Flask test client. Use
                    parametrization when the same behavior needs to be tested with several input values.
                    """,
                    [
                        ("What prefix do pytest test functions commonly use?", "test_", ["check_", "test_", "run_"]),
                        ("Which Python statement is commonly used to check an expected value in pytest?", "assert", ["assert", "return", "yield"]),
                    ],
                    [
                        "Write pytest tests for a function that calculates a discount. Cover a normal case, zero discount and invalid negative input.",
                        "Create a pytest fixture that returns a sample user dictionary and use it in two test functions.",
                    ],
                ),
                _lesson(
                    "Testing Flask endpoints",
                    "Exercise routes with a test client without starting a real web server.",
                    """
                    Flask provides a test client that sends requests to an application in tests without
                    opening a network port. It can call endpoints, submit JSON and inspect response status
                    codes, headers and data. Configure the application for testing before creating the
                    client.

                    Endpoint tests should verify both successful and failing cases. For a creation route,
                    check that valid input returns the intended status code and response fields. Also test
                    missing fields, invalid types, unauthenticated requests and insufficient permissions.

                    Keep tests isolated from production data. Use a dedicated test database or a temporary
                    database and clean up between tests. Avoid making tests depend on records left behind
                    by previous test runs.
                    """,
                    [
                        ("What does Flask's test client let you do?", "Send requests to the app inside tests", ["Deploy the app", "Send requests to the app inside tests", "Compile Python modules"]),
                        ("Should endpoint tests use the production database?", "No", ["Yes", "No", "Only for GET requests"]),
                    ],
                    [
                        "Write a test for `GET /health` that checks for status 200 and a JSON response containing `status: ok`.",
                        "Test a protected endpoint twice: once without a token expecting 401, and once with a valid test identity expecting success.",
                    ],
                ),
                _lesson(
                    "Mocking, fixtures and test isolation",
                    "Replace external dependencies during tests and keep test cases independent.",
                    """
                    A unit test should not need a real payment provider, email server or remote API. A mock
                    or fake dependency lets a test control the behavior of that external component and
                    verify how the application interacts with it. Python's `unittest.mock` provides tools
                    such as `Mock` and `patch`.

                    Dependency injection makes testing easier because a service can receive a repository
                    or client instead of constructing it internally. A test can pass a fake repository
                    that returns predictable data. Use mocks carefully: a test that asserts every
                    internal call can become fragile when implementation details change.

                    Test isolation means one test should not depend on another test's state. Use fixtures
                    for setup and teardown, roll back database transactions or recreate test data between
                    cases, and avoid shared mutable globals.
                    """,
                    [
                        ("What is a common reason to mock an external API in a unit test?", "To make the test controlled and independent of the network", ["To make the test use production data", "To make the test controlled and independent of the network", "To remove all assertions"]),
                        ("What does test isolation mean?", "Tests do not depend on each other's state", ["All tests share one mutable object", "Tests do not depend on each other's state", "Tests run only once"]),
                    ],
                    [
                        "Write a service that accepts an email sender as a dependency. In a unit test, pass a fake sender and verify the service requests one email to be sent.",
                        "Use `unittest.mock.patch` to replace a function that calls an external service and test the behavior when that service succeeds and fails.",
                    ],
                ),
                _lesson(
                    "Logging, debugging and code quality",
                    "Diagnose backend failures with structured logs and maintainable development practices.",
                    """
                    Logging records events that help developers understand what an application is doing.
                    Python's `logging` module supports levels such as DEBUG, INFO, WARNING, ERROR and
                    CRITICAL. Choose levels consistently: routine lifecycle events may be INFO, unusual
                    but recoverable conditions may be WARNING, and failed operations may be ERROR.

                    Logs should contain useful context such as a request ID, route, operation name and
                    relevant non-sensitive identifiers. Never log passwords, access tokens, secret keys
                    or full payment details. In production, send logs to the platform's centralized log
                    collection system when available.

                    Debugging is a process: reproduce the problem, inspect the traceback and relevant
                    state, isolate the cause, make a minimal correction and add a regression test. Linters
                    and formatters can catch common mistakes and keep code style consistent, but they do
                    not replace tests or code review.
                    """,
                    [
                        ("Which logging level is intended for an error that prevents an operation from completing?", "ERROR", ["DEBUG", "ERROR", "INFO"]),
                        ("Which information should never be written to ordinary application logs?", "Passwords and access tokens", ["Request IDs", "Route names", "Passwords and access tokens"]),
                    ],
                    [
                        "Replace a debugging `print()` in a Flask service with a logger call. Include a useful operation name but do not include sensitive data.",
                        "Create a short debugging checklist for an API endpoint that returns an unexpected 500 response.",
                    ],
                ),
            ],
        },
        {
            "name": "Docker, Deployment and Production Basics",
            "lessons": [
                _lesson(
                    "Docker images and containers",
                    "Understand how Docker packages and runs a backend application.",
                    """
                    Docker packages an application and its runtime dependencies into an image. A
                    container is a running instance of an image. Images are built from a Dockerfile,
                    which describes a sequence of instructions such as selecting a base image, copying
                    files, installing dependencies and defining the startup command.

                    Containers help make development and deployment environments more consistent. They
                    are isolated processes, not complete virtual machines. Keep images reasonably small,
                    pin important dependency versions and avoid copying secrets into image layers.

                    A Flask application in production should be started by a production-capable WSGI
                    server rather than Flask's development server. The container should start the server
                    process directly and write logs to standard output and standard error so the runtime
                    can collect them.
                    """,
                    [
                        ("What does a Dockerfile describe?", "How to build an image", ["How to create a SQL table", "How to build an image", "How to write a pytest fixture"]),
                        ("What is a running instance of a Docker image called?", "Container", ["Volume", "Container", "Layer cache"]),
                    ],
                    [
                        "Write a Dockerfile for a small Flask application: select a Python base image, set a working directory, install requirements, copy the code and define a startup command.",
                        "Build the image and run a container with a port mapping so the Flask API can be reached from the host machine.",
                    ],
                ),
                _lesson(
                    "Docker Compose and local infrastructure",
                    "Run an API and PostgreSQL together with reproducible local configuration.",
                    """
                    Docker Compose describes a multi-container application in a YAML file. A typical
                    backend development environment may include an API service and a PostgreSQL service.
                    Compose can define build instructions, images, ports, environment variables, volumes
                    and service dependencies.

                    Containers in the same Compose project can usually reach one another by service name.
                    For example, the API can connect to PostgreSQL using the database service name as
                    the hostname rather than `localhost`. Inside a container, `localhost` refers to that
                    same container.

                    Volumes can preserve database files between container restarts. Environment variables
                    configure the services, but real production secrets should be managed securely. A
                    healthy local setup should also account for database readiness rather than assuming
                    that a started container is immediately ready to accept connections.
                    """,
                    [
                        ("How can one Compose service usually reach another service?", "By its service name", ["By its container's localhost", "By its service name", "Only by a public IP address"]),
                        ("What is a common purpose of a named volume for PostgreSQL?", "Persist database data", ["Persist database data", "Expose Python source code publicly", "Replace authentication"]),
                    ],
                    [
                        "Create a Compose file with `api` and `db` services. Configure the API to connect to PostgreSQL using the database service name as the hostname.",
                        "Add a persistent named volume for PostgreSQL data and document which port is exposed to the host.",
                    ],
                ),
                _lesson(
                    "Production configuration and deployment",
                    "Prepare a backend application for a server environment.",
                    """
                    Production deployment differs from local development. Use a production WSGI server,
                    disable debug mode, configure a strong secret key, set allowed origins deliberately
                    and provide a database connection through environment or secret configuration.
                    The process should fail clearly when required configuration is missing.

                    A deployment commonly includes a reverse proxy or platform ingress that handles
                    incoming traffic and forwards requests to the application server. HTTPS should be
                    enabled at the edge or through the hosting platform. Database migrations must be
                    applied in a controlled release process, with backups and a rollback plan for risky
                    changes.

                    A deployment checklist should include health checks, logs, resource limits, dependency
                    versions, database connectivity and a way to restore data. Never use Flask's
                    interactive debugger on a publicly reachable production service.
                    """,
                    [
                        ("Should Flask debug mode be enabled on a public production server?", "No", ["Yes", "No", "Only on the database port"]),
                        ("What is a common production server interface used by Flask applications?", "WSGI", ["WSGI", "SMTP", "FTP"]),
                    ],
                    [
                        "Create a production configuration that reads the secret key and database URL from environment variables and disables debug mode.",
                        "Write a deployment checklist for a Flask API backed by PostgreSQL, including migrations, HTTPS, logs, health checks and backups.",
                    ],
                ),
                _lesson(
                    "CI basics and a backend release workflow",
                    "Automate checks so that broken code is caught before deployment.",
                    """
                    Continuous Integration (CI) runs automated checks when code is pushed or a pull
                    request is opened. A basic backend pipeline can install dependencies, run formatting
                    or lint checks, execute unit and API tests, and build a Docker image. The exact tools
                    depend on the repository and hosting platform.

                    Keep the pipeline repeatable. Pin dependencies, use a known Python version and
                    provide test configuration explicitly. Do not put production credentials into a
                    workflow file. Use the CI platform's protected secrets and grant the workflow only
                    the permissions it needs.

                    A release workflow should promote a tested artifact rather than rebuilding arbitrary
                    code on the production server. Deployments should be observable and reversible where
                    practical. After deployment, check health endpoints, logs and key user flows.
                    """,
                    [
                        ("What is a primary purpose of Continuous Integration?", "Run automated checks on code changes", ["Manually edit production data", "Run automated checks on code changes", "Replace version control"]),
                        ("Where should CI access tokens and deployment secrets be stored?", "In the CI platform's protected secrets", ["In a committed source file", "In the CI platform's protected secrets", "In frontend JavaScript"]),
                    ],
                    [
                        "Create a simple CI workflow that installs Python dependencies and runs pytest on each pull request.",
                        "Extend the workflow to build a Docker image after tests pass. Document which secrets, if any, are required for deployment.",
                    ],
                ),
            ],
        },
    ],
}


# Additional practical depth for the original 37 lessons.
LESSON_CONTEXTS = {
    "Functions, parameters and return values": "In a registration use case, keep normalization, input validation, password hashing and persistence as separate operations. Each function should have an explicit contract: accepted inputs, returned value and possible exceptions. This makes it possible to test validation without starting Flask or connecting to PostgreSQL.",
    "Collections and comprehensions": "A course catalogue commonly needs a list that preserves display order, a set of IDs for duplicate checks, and a dictionary for fast lookup by ID. Choose the collection based on the operation instead of repeatedly scanning a list. If the order must be stable, sort explicitly rather than relying on incidental database ordering.",
    "Exceptions and safe error handling": "A missing course is an expected domain outcome, while a database connection failure is an infrastructure problem. Let the service express the meaningful failure and let the HTTP boundary translate known failures into 404, 409 or 503 responses. Keep unexpected exceptions visible in protected logs.",
    "Modules, packages and virtual environments": "As the course platform grows, separate route declarations, business use cases, persistence code and configuration. Keep imports flowing in one understandable direction. Install dependencies into the project's virtual environment and document exact versions so a new developer or CI runner can reproduce the setup.",
    "Classes, objects and constructors": "A CourseProgress object can hold a course ID and a set of completed lesson IDs, then calculate progress from that state. Its constructor should establish a valid initial state. Avoid putting one global mutable list on the class, because that would accidentally share progress between instances.",
    "Encapsulation, properties and dataclasses": "A pagination value object can validate that page is positive and page_size is within an allowed maximum. A dataclass is convenient for carrying the values, while a schema library is more suitable for validating untrusted HTTP input. Keep those responsibilities explicit instead of assuming a dataclass validates everything.",
    "Inheritance and composition": "An EnrollmentService may need a repository and a notification sender. Inject those collaborators instead of making the service inherit from a database model or a concrete email client. A fake implementation can then be passed during tests, and a real adapter can be selected in the application configuration.",
    "SOLID principles and service layers": "A create-course endpoint should translate HTTP input and call a use case; the use case checks ownership and business rules; a repository persists the course. This separation is useful when the same operation must later be triggered by an admin panel, a background job or a command-line tool.",
    "How the web works: clients, servers and requests": "When the frontend sends a request to the API, verify the exact URL, host, port, HTTP method and network response. A connection-refused error means a TCP connection could not be established; it is different from an API returning a 404 or 500. Trace the request layer by layer before changing code.",
    "HTTP methods, status codes and headers": "For course creation, POST can return 201 with the created resource or its identifier. A duplicate course slug might return 409, invalid input 400 or 422 depending on the API convention, and an unauthenticated request 401. Write these decisions into the API contract so the React client can respond predictably.",
    "REST API resource design": "Model course and lesson resources with predictable paths such as `/courses`, `/courses/{course_id}` and `/courses/{course_id}/lessons`. Add pagination and allowlisted filters for large collections. Do not let the client choose arbitrary SQL column names or access a resource merely by guessing its ID.",
    "JSON, cookies, CORS and API clients": "A React development server on one origin calling Flask on another may trigger a preflight OPTIONS request. The API must handle the preflight and allow the exact origin, method and headers used by the browser. CORS is not a substitute for JWT verification, ownership checks or CSRF protection.",
    "Your first Flask application and routes": "Start with a health route and a small resource route, then introduce an application factory as extensions and configuration grow. Register blueprints once during app creation. Avoid importing the global app into every route module, because that pattern often creates circular imports and makes tests harder to isolate.",
    "Reading requests and creating responses": "For a POST endpoint, parse JSON, check that the payload is an object, validate required fields and return a clear 4xx response for invalid input. Serialize database objects deliberately and return only public fields. The React client should be able to rely on a stable response shape and status code.",
    "Blueprints and application structure": "Put authentication endpoints in one blueprint and course endpoints in another, then register both from the application factory. Keep service code independent of Flask's request proxy. That way, course enrollment logic can be reused by an API route and a background worker without creating a fake HTTP request.",
    "Configuration, environment variables and error handlers": "Use separate settings for development, tests and production. Keep the database URL and signing secret outside the repository. A centralized error handler can convert a known `ResourceNotFound` exception into a 404 response while logging unexpected errors without exposing traceback details to the browser.",
    "Decorators and request middleware patterns": "An authentication decorator must validate the credential, derive the user identity from trusted claims and preserve the route's function signature. If it injects `user_id`, the decorated function must accept that argument. Authentication should not be hidden inside a decorator that also performs unrelated ownership or business checks.",
    "Relational databases, tables and constraints": "The learning platform might have users, courses, topics, lessons and enrollments. Use primary keys, foreign keys, unique constraints and not-null constraints to protect relationships. Choose column types according to the data: short labels may use bounded strings, while lesson content should use a large text type.",
    "SQL queries: SELECT, INSERT, UPDATE and DELETE": "A course list endpoint should filter and paginate in PostgreSQL rather than loading every course into Python. Every user-supplied value must be bound as a parameter. For updates and deletes, inspect the affected row count and distinguish a missing record from a successful change.",
    "JOINs, relationships and aggregation": "A dashboard may need each course and its number of enrolled students, including courses with zero enrollments. A LEFT JOIN preserves those courses; COUNT and GROUP BY produce the aggregate. Check for row multiplication when joining multiple one-to-many relationships in the same query.",
    "Transactions, indexes and query performance": "Enrollment may require inserting an enrollment row and updating course capacity as one logical operation. Use a transaction and a database-level concurrency strategy so simultaneous requests cannot oversubscribe the course. Add indexes based on actual filters and inspect query plans instead of indexing every column.",
    "SQLAlchemy models and database columns": "If lesson names may be longer than 40 characters, changing `db.String(40)` in the model is only part of the task. The existing PostgreSQL column must also be altered through a migration. `create_all()` creates missing tables but does not update an existing column definition.",
    "Sessions, queries and CRUD operations with SQLAlchemy": "A request-scoped SQLAlchemy session tracks pending objects and transaction state. Add and commit only after the use case has validated its inputs and permissions. If a flush or commit fails, roll back before reusing the session. Query and paginate in SQL, and inspect relationship loading to avoid N+1 queries.",
    "One-to-many and many-to-many relationships": "A course has many lessons, while a user can enroll in many courses and each course can have many users. The enrollment association can store progress and completion timestamps, so it is often better represented as its own model than as a bare many-to-many link. Define delete behavior carefully.",
    "Database migrations with Alembic": "A migration should describe a reproducible schema transition for every environment. Review autogenerated operations manually, especially when renaming fields or changing types. For a live system, prefer staged changes that remain compatible with both the old and new application versions during deployment.",
    "Password hashing and secure registration": "On registration, validate the payload, normalize the login identifier, hash the password with a maintained password-hashing library and store only the resulting hash. On login, verify the submitted password with the library. Never log the password or send the stored hash back to the client.",
    "Sessions and JSON Web Tokens": "A protected route should verify the token signature and expiry before trusting its subject claim. A decoded JWT is not necessarily a valid JWT, and its payload is not encrypted by default. Choose token lifetime and revocation behavior deliberately, and never write authorization headers to logs.",
    "Authorization, roles and ownership checks": "A valid student token should not allow the student to edit another student's course or view another account's private progress. Load the requested resource and check ownership or role permissions on the server. Test cross-account access with two distinct test users, not only the owner happy path.",
    "Common API vulnerabilities and secure input handling": "Treat request bodies, query parameters, file uploads and identifiers as untrusted. Parameterize SQL, enforce object-level authorization, limit upload sizes and protect outbound URL fetches from internal-network access. Use least-privilege database credentials and do not expose internal exception messages to clients.",
    "Unit testing with pytest": "Test pure functions first: validation, calculations, permission policies and transformations. Include normal cases, boundary values and invalid input. Use `pytest.raises` for expected exceptions and parameterization for repeated input cases. A test should describe observable behavior rather than duplicate the implementation line by line.",
    "Testing Flask endpoints": "Use Flask's test client to verify status codes, JSON shape and authentication behavior without opening a network port. Point tests at a dedicated test database. Cover malformed JSON, missing fields, duplicate records, missing resources, unauthorized access and forbidden cross-account access.",
    "Mocking, fixtures and test isolation": "Inject external services such as email, payment and storage clients so tests can substitute fakes. Use fixtures to create and clean test data. Mock at clear boundaries rather than mocking every internal helper, and ensure tests pass independently without relying on execution order or shared global state.",
    "Logging, debugging and code quality": "Attach a request ID to logs and include route, status, duration and relevant non-sensitive identifiers. Reproduce the failure, identify its layer and test one hypothesis at a time. Use linting, formatting, static typing and automated tests as complementary checks, not as substitutes for code review.",
    "Docker images and containers": "Build the API image from a Dockerfile and run it with configuration supplied at startup. Keep secrets out of image layers, use `.dockerignore`, and do not store database files only in a disposable container filesystem. The same image should be promoted between environments with configuration changed externally.",
    "Docker Compose and local infrastructure": "In Compose, the API normally reaches PostgreSQL using the service name such as `db`, not `localhost` inside the API container. Persist database data in a named volume. Startup ordering does not prove readiness, so add health checks and connection retry behavior where needed.",
    "Production configuration and deployment": "Run Flask behind a production WSGI server such as Gunicorn and a properly configured reverse proxy. Configure HTTPS, secrets, database migrations, backups, logs and health checks. Test restore procedures and plan how to roll back application code without undoing or corrupting committed business data.",
    "CI basics and a backend release workflow": "A pull-request pipeline should install dependencies, run linting and tests, then build the application artifact. Keep deployment credentials in protected CI secrets. Deploy a tested, identifiable image, apply compatible migrations and verify health and key user flows after rollout.",
}

for _topic in BACKEND["topics"]:
    for _lesson_item in _topic["lessons"]:
        _lesson_item["content"] += "\n\n### Practical backend scenario\n\n" + LESSON_CONTEXTS[_lesson_item["name"]]
        _lesson_item["content"] += "\n\n### How to check your understanding\n\nAfter studying this topic, you should be able to explain the concept without repeating its definition, implement a small isolated example, identify at least one failure case, and test that failure deliberately. In a backend project, also trace how this concept affects the HTTP contract, persistence layer, security boundary or operational behavior. If you cannot explain the trade-off, revisit the example and change one assumption to see what breaks."
        _lesson_item["exercise"]["tasks"].append({"task": f"Extend the example from '{_lesson_item['name']}' with input validation, an explicit failure case and an automated test. Explain why your chosen behavior is correct."})

# New advanced modules: every lesson contains an explanation, concrete examples,
# five knowledge checks and three practical exercises.
ADVANCED_TOPICS = [
    {
        "name": "Asynchronous Python and Concurrency",
        "lessons": [
            _lesson(
                "Concurrency, parallelism and the event loop",
                "Understand why async Python is useful for I/O-heavy backend workloads.",
                r"""
Concurrency means several tasks can make progress during overlapping periods. Parallelism means tasks execute at the same instant, typically on different CPU cores. A web server can handle many requests concurrently even when one process is not executing Python bytecode on several cores at once.

Python's `asyncio` event loop coordinates cooperative tasks. A coroutine runs until it reaches an `await` point, where it may suspend and let another ready task run. This is useful when requests spend time waiting for HTTP responses, sockets or asynchronous database operations. While one coroutine waits for the network, the event loop can progress another coroutine.

```python
import asyncio

async def fetch_label(label: str) -> str:
    await asyncio.sleep(1)  # represents non-blocking I/O
    return label

async def main():
    results = await asyncio.gather(
        fetch_label("course"), fetch_label("lesson")
    )
    print(results)

asyncio.run(main())
```

Calling an async function creates a coroutine object; it does not run the function to completion. The coroutine must be awaited or scheduled. Async does not automatically make CPU-heavy code faster: a CPU-bound function can occupy the event-loop thread and delay every other task. Use a process pool or dedicated worker for expensive CPU work, and measure before choosing a concurrency model.
                """,
                [
                    ("What is concurrency?", "Tasks make progress during overlapping periods", ["Tasks make progress during overlapping periods", "Every task runs on a separate CPU core", "Only one task exists"]),
                    ("What coordinates asyncio coroutines?", "The event loop", ["The event loop", "The SQL query planner", "The Docker engine"]),
                    ("What does an async function call produce?", "A coroutine object", ["A completed response", "A coroutine object", "A database transaction"]),
                    ("Which workload is a typical asyncio use case?", "Many network I/O waits", ["Many network I/O waits", "A CPU-only image transformation", "A synchronous sorting loop"]),
                    ("Does async automatically provide CPU parallelism?", "No", ["Yes", "No", "Only for GET requests"]),
                ],
                [
                    "Compare sequential awaiting with asyncio.gather for two simulated network operations.",
                    "Explain what happens if a coroutine is created but never awaited or scheduled.",
                    "Identify three I/O operations in a backend that could use asynchronous libraries.",
                ],
            ),
            _lesson(
                "async and await: coroutines and non-blocking I/O",
                "Write coroutine code without blocking the event loop.",
                r"""
`async def` declares a coroutine function. `await` suspends the current coroutine until an awaitable completes. Awaitables include coroutine objects, tasks and futures. The event loop can switch to other ready tasks while the current coroutine is waiting, but only when the awaited operation actually yields control.

A common error is calling a blocking function inside an async endpoint. `time.sleep(5)` blocks the event-loop thread, so other coroutines on that loop cannot progress. Use `await asyncio.sleep(5)` for an asynchronous delay. For outbound HTTP, use an async-capable client such as `httpx.AsyncClient` rather than calling a synchronous client directly in the event loop.

```python
import httpx

async def load_status(url: str) -> int:
    async with httpx.AsyncClient(timeout=5.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.status_code
```

Set timeouts for network operations because remote systems can become slow or unavailable. Use context managers to close clients and resources. Async and sync code may coexist, but the boundary needs care: a blocking library may need a thread-pool boundary, or an async alternative may be more appropriate. A simple synchronous Flask service can still be the right choice when its workload and traffic do not justify async complexity.
                """,
                [
                    ("What does await do?", "Suspends the current coroutine until an awaitable completes", ["Starts a new process", "Suspends the current coroutine until an awaitable completes", "Commits a transaction"]),
                    ("Why is time.sleep dangerous in an async endpoint?", "It blocks the event-loop thread", ["It blocks the event-loop thread", "It validates request data", "It closes every connection"]),
                    ("Which is an async HTTP client?", "httpx.AsyncClient", ["requests.get", "httpx.AsyncClient", "psycopg2 cursor"]),
                    ("Why configure an outbound HTTP timeout?", "To bound waiting for a slow remote service", ["To guarantee success", "To bound waiting for a slow remote service", "To disable TLS"]),
                    ("Must every library in an application be async?", "No, but sync and async boundaries must be managed", ["Yes, always", "No, but sync and async boundaries must be managed", "No, blocking calls never matter"]),
                ],
                [
                    "Rewrite a blocking sleep example as a coroutine and measure two concurrent waits.",
                    "Call a test HTTP endpoint using an async client with timeout and status validation.",
                    "Find a blocking call in a sample async route and propose a safe alternative.",
                ],
            ),
            _lesson(
                "Threads, processes, the GIL and workload selection",
                "Choose threads, processes or asyncio based on the workload instead of habit.",
                r"""
Threads share memory inside one process and are useful for I/O-bound work when a library blocks while waiting. Processes have separate memory spaces and can use multiple CPU cores, which makes them suitable for CPU-heavy work. Asyncio uses cooperative tasks in an event loop and can efficiently manage many concurrent I/O waits when the libraries support non-blocking operations.

In conventional CPython builds, the Global Interpreter Lock has historically limited simultaneous execution of Python bytecode by multiple threads in one process. This does not make threads useless: while one thread waits on I/O, another can run. Python runtime options evolve, so verify the interpreter build and version rather than treating old assumptions as permanent facts.

Do not generate a huge report or run expensive CPU calculations directly in a latency-sensitive request handler. Move such work to a process pool or durable background worker. For network and database waits, async or threads may be appropriate depending on the driver and server model. Every extra worker consumes memory and may open more database connections. Measure CPU, latency, throughput, queue depth and pool saturation before scaling.
                """,
                [
                    ("Which model is commonly suitable for CPU-bound Python work?", "Multiple processes", ["Multiple processes", "Only one event loop", "A browser cookie"]),
                    ("Why can threads help with I/O-bound work?", "A waiting thread allows other work to progress", ["They create a new database", "A waiting thread allows other work to progress", "They disable networking"]),
                    ("What do asyncio tasks rely on?", "Cooperative suspension at await points", ["Cooperative suspension at await points", "Automatic CPU parallelism", "One process per coroutine"]),
                    ("What can too many worker-local database pools cause?", "The database connection limit can be exhausted", ["The database connection limit can be exhausted", "The Docker image shrinks", "SQL indexes disappear"]),
                    ("What should guide concurrency decisions?", "Measured workload and resource constraints", ["More workers are always better", "Measured workload and resource constraints", "The number of Python files"]),
                ],
                [
                    "Classify ten backend operations as mainly CPU-bound or I/O-bound and explain why.",
                    "Write a ThreadPoolExecutor example and a ProcessPoolExecutor example.",
                    "Estimate total PostgreSQL connections across API and worker processes.",
                ],
            ),
            _lesson(
                "Timeouts, cancellation, semaphores and task groups",
                "Bound concurrent work and make asynchronous failures predictable.",
                r"""
Launching hundreds of outbound requests at once can exhaust sockets, memory or the remote service. An `asyncio.Semaphore` limits how many coroutines may enter a section at the same time. A timeout bounds how long the application waits. Cancellation allows a task to stop when the caller no longer needs its result or when a parent operation is cancelled.

```python
import asyncio

async def limited_call(semaphore, operation):
    async with semaphore:
        return await asyncio.wait_for(operation(), timeout=3)
```

Real code must decide what happens when one operation fails: fail the whole request, return partial results or retry a transient failure. Do not retry every exception. Retrying a non-idempotent payment call can charge a customer twice unless the provider supports an idempotency key.

Python 3.11 introduced `asyncio.TaskGroup`, which provides structured concurrency: child tasks are scoped to a block and failures surface when the group exits. This can be easier to reason about than detached fire-and-forget tasks. Durable long-running work should normally be placed in a task queue with status tracking, rather than relying on an untracked coroutine that may disappear when the web process restarts.
                """,
                [
                    ("What does asyncio.Semaphore limit?", "The number of concurrent entries", ["The number of SQL tables", "The number of concurrent entries", "The size of a JWT"]),
                    ("Why use a timeout?", "To bound waiting for an operation", ["To guarantee success", "To bound waiting for an operation", "To make code parallel"]),
                    ("Why are retries dangerous for non-idempotent operations?", "They can repeat side effects", ["They corrupt Python memory", "They can repeat side effects", "They disable transactions"]),
                    ("What does structured concurrency help manage?", "The lifetime and failures of child tasks", ["The lifetime and failures of child tasks", "Schema versions", "Static files"]),
                    ("Where should durable long-running work usually run?", "In a dedicated task queue and worker", ["In an untracked request coroutine", "In a dedicated task queue and worker", "Inside a frontend component"]),
                ],
                [
                    "Add a semaphore to limit concurrent calls to a simulated provider.",
                    "Add timeout handling and distinguish timeouts from invalid input.",
                    "Design separate retry behavior for an idempotent read and a payment operation.",
                ],
            ),
        ],
    },
]

ADVANCED_TOPICS.extend([
    {
        "name": "FastAPI and Modern API Development",
        "lessons": [
            _lesson(
                "FastAPI application, path operations and Pydantic schemas",
                "Build typed API endpoints and validate incoming and outgoing data.",
                r"""
FastAPI is a Python web framework built around type hints and the ASGI ecosystem. A path operation connects a URL and HTTP method to a Python function. FastAPI inspects the function signature to determine whether values come from the path, query string, headers or request body. Pydantic models parse and validate structured request data.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class CourseCreate(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    description: str = Field(default="", max_length=2000)

@app.post("/courses", status_code=201)
async def create_course(payload: CourseCreate):
    return {"name": payload.name, "description": payload.description}
```

The schema is a boundary between untrusted input and application code. It can enforce types and constraints before the handler runs. A response model separately defines which fields the API exposes, helping prevent internal fields from leaking. Request schemas should not automatically be treated as database models: they usually have different fields and lifecycles.

FastAPI generates an OpenAPI description and interactive documentation from routes and schemas. This helps frontend integration and contract review, but it does not remove the need to design stable endpoints or write tests. Keep endpoint functions focused and move multi-step business rules into services just as you would in Flask.
                """,
                [
                    ("What does FastAPI use Pydantic for?", "Parsing and validating data models", ["Rendering CSS", "Parsing and validating data models", "Database backups"]),
                    ("Where does a path parameter come from?", "A dynamic URL path segment", ["A dynamic URL path segment", "Only a cookie", "A Docker volume"]),
                    ("What is a response model useful for?", "Defining the public response shape", ["Storing passwords", "Defining the public response shape", "Opening database connections"]),
                    ("What specification does FastAPI generate?", "OpenAPI", ["OpenAPI", "SMTP", "DNS"]),
                    ("Should complex business logic live in endpoint functions?", "No, it should be separated into services", ["Yes, always", "No, it should be separated into services", "Only with async"]),
                ],
                [
                    "Create a CourseCreate model with title constraints and a default description.",
                    "Implement GET and POST course endpoints with response models and correct status codes.",
                    "Inspect the generated OpenAPI docs and explain how a frontend developer can use them.",
                ],
            ),
            _lesson(
                "Dependency injection and application configuration in FastAPI",
                "Use dependencies for authentication, database sessions and shared request logic.",
                r"""
FastAPI dependencies let a route declare what it needs. A dependency can provide a database session, resolve the current user, validate a query parameter or check permission. This makes endpoint requirements explicit and reduces duplicated setup code.

```python
from typing import Annotated
from fastapi import Depends, FastAPI

app = FastAPI()

def get_current_user():
    # Demonstration only: replace with real credential verification.
    return {"user_id": 7, "role": "student"}

CurrentUser = Annotated[dict, Depends(get_current_user)]

@app.get("/me")
async def read_me(user: CurrentUser):
    return user
```

The example demonstrates dependency wiring only. A real authentication dependency must verify the credential and derive identity from trusted claims. Never treat a user ID supplied directly in a request body as proof of identity.

Settings should be loaded from environment variables or a dedicated settings object. Keep secrets out of committed source code and provide dependency overrides for tests, allowing an endpoint test to use a test database or fake identity. Dependency overrides are particularly useful for authorization tests involving several users and roles.
                """,
                [
                    ("What is a FastAPI dependency useful for?", "Providing reusable request-scoped functionality", ["Providing reusable request-scoped functionality", "Compressing Docker layers", "Replacing SQL constraints"]),
                    ("What does Depends declare?", "A dependency needed by an endpoint", ["A dependency needed by an endpoint", "Only a migration", "An HTML template"]),
                    ("Where should secrets be configured?", "Environment configuration or a secret manager", ["Committed Python source", "Environment configuration or a secret manager", "Public API docs"]),
                    ("Why override dependencies in tests?", "To provide controlled fake collaborators", ["To bypass every assertion", "To provide controlled fake collaborators", "To deploy the app"]),
                    ("Does a submitted user_id prove identity?", "No", ["Yes", "No", "Only if it is an integer"]),
                ],
                [
                    "Create a dependency that yields a database session and guarantees cleanup.",
                    "Create a current-user dependency and override it in tests with two identities.",
                    "Move a secret key and database URL into environment-based settings.",
                ],
            ),
            _lesson(
                "Validation, exception handling and OpenAPI documentation",
                "Create predictable validation errors and document the API contract for its consumers.",
                r"""
Validation belongs at the boundary where external data enters the application. Pydantic can validate field types, lengths, numeric bounds, allowed values and nested models. Validation should reject invalid states while remaining compatible with legitimate future values. A frontend form is not a security layer: callers can send arbitrary HTTP requests.

FastAPI has built-in handling for request validation errors and HTTP exceptions. Raise `HTTPException` for expected HTTP-level failures such as a missing resource or forbidden operation. Use exception handlers for application-wide translation when a domain service raises a known exception. Avoid catching every exception and converting it to 200 OK, because that hides defects and breaks the API contract.

OpenAPI documentation should describe request schemas, response models, status codes, authentication requirements and expected errors. Examples are especially helpful for nested request bodies. Generated documentation is a starting point: check whether its descriptions match real behavior. Breaking schema changes can break generated clients and frontend types, so review the API schema with the same care as source code.
                """,
                [
                    ("Where should external request data be validated?", "At the application boundary", ["Only in the browser", "At the application boundary", "After database insertion"]),
                    ("What is HTTPException used for?", "Returning an intentional HTTP error", ["Returning an intentional HTTP error", "Creating a virtual environment", "Encrypting a password"]),
                    ("Why should unexpected exceptions not become 200 OK?", "It hides failures and misleads clients", ["It hides failures and misleads clients", "It improves authorization", "It guarantees retries"]),
                    ("What does OpenAPI describe?", "The API operations and data contract", ["The API operations and data contract", "CPU cache contents", "Only database indexes"]),
                    ("Can an incompatible schema change break a frontend client?", "Yes", ["No", "Yes", "Only if the host changes"]),
                ],
                [
                    "Add validation constraints to a registration schema and test boundary values.",
                    "Create consistent 404 and 403 errors for missing and forbidden resources.",
                    "Document an endpoint with request examples and success and error schemas.",
                ],
            ),
            _lesson(
                "Async SQLAlchemy and database sessions in FastAPI",
                "Manage asynchronous database access and one session per unit of work.",
                r"""
FastAPI supports synchronous and asynchronous endpoint functions, but the database library must match the execution model. SQLAlchemy provides an async engine and `AsyncSession` for supported asynchronous drivers. An async endpoint does not magically make a synchronous database call non-blocking. If a blocking driver runs directly on the event-loop thread, it can stall other tasks.

A common pattern is a dependency that creates an `AsyncSession`, yields it to the endpoint or service, and closes it afterward. The unit of work decides when to commit. A read-only operation may not need a commit; a write use case should commit after related changes succeed and roll back on failure. Do not share one session concurrently between unrelated tasks: a session represents mutable transaction state and is not a general-purpose connection pool.

Async database access adds complexity. Use it when concurrent I/O and the ASGI stack justify it, and understand the selected driver, pool size, transaction behavior and migration tooling. Synchronous SQLAlchemy remains valid for many Flask services. Choose based on measured needs and operational experience, not on the belief that async is always superior.
                """,
                [
                    ("Does an async endpoint make a synchronous database driver non-blocking?", "No", ["Yes", "No", "Only with Pydantic"]),
                    ("What does AsyncSession represent?", "Mutable unit-of-work and transaction state", ["A global thread-safe cache", "Mutable unit-of-work and transaction state", "A JWT payload"]),
                    ("Should one AsyncSession be shared by unrelated concurrent tasks?", "No", ["Yes", "No", "Only for reads"]),
                    ("When should a write use case commit?", "After related changes have succeeded", ["Before validation", "After related changes have succeeded", "Before opening a session"]),
                    ("Is async SQLAlchemy required for every FastAPI app?", "No", ["Yes", "No", "Only for REST APIs"]),
                ],
                [
                    "Write a dependency that yields an AsyncSession and closes it after request processing.",
                    "Implement an async repository method to select one course by ID and handle a missing row.",
                    "Compare sync and async database call paths and identify where blocking can occur.",
                ],
            ),
        ],
    },
    {
        "name": "Redis, Caching and Background Jobs",
        "lessons": [
            _lesson(
                "Caching fundamentals and cache-aside pattern",
                "Use Redis to reduce repeated reads while understanding invalidation and stale data.",
                r"""
A cache stores a copy of data so a later read can be served more quickly or without repeating an expensive operation. Redis is an in-memory data store commonly used for caching, rate limits, ephemeral state and coordination. The primary database normally remains the source of truth for durable business data.

In the cache-aside pattern, the application checks the cache first. If the key exists, it returns the cached value. If not, it reads from the database, stores the result with a time-to-live (TTL), and returns it. A TTL limits how long stale data may remain, but it does not solve every invalidation problem. When a record changes, the application may delete or update the associated key.

```python
def get_course(course_id, redis_client, repository):
    key = f"course:{course_id}"
    cached = redis_client.get(key)
    if cached is not None:
        return decode_course(cached)
    course = repository.get(course_id)
    if course is not None:
        redis_client.setex(key, 300, encode_course(course))
    return course
```

A real implementation needs serialization and an outage policy. If Redis is unavailable, the service may fall back to PostgreSQL if database capacity allows. Avoid caching sensitive data without a clear keying and access-control strategy. Include tenant or user scope in keys whenever results differ by identity or permission.
                """,
                [
                    ("What is normally the source of truth when Redis is a cache?", "The primary database", ["The browser cache", "The primary database", "The Redis key name"]),
                    ("What does TTL control?", "How long a cached key is intended to live", ["How long a cached key is intended to live", "The primary key", "The number of routes"]),
                    ("What happens after a cache miss?", "The application reads the source and may populate the cache", ["The database is deleted", "The application reads the source and may populate the cache", "The request is always rejected"]),
                    ("Why scope some cache keys by user or tenant?", "To avoid returning another identity's data", ["To compress values", "To avoid returning another identity's data", "To disable TTL"]),
                    ("Does caching remove the need to handle stale data?", "No", ["Yes", "No", "Only with JSON"]),
                ],
                [
                    "Implement a cache-aside lookup for course details with a five-minute TTL.",
                    "Design cache invalidation for a course update and explain the stale-data window.",
                    "Define a fallback policy for Redis being unavailable while PostgreSQL is healthy.",
                ],
            ),
            _lesson(
                "Redis data structures, expiration and rate limiting",
                "Choose Redis data structures for counters, sets and short-lived coordination state.",
                r"""
Redis supports strings, hashes, lists, sets, sorted sets and streams. Strings can hold serialized values or atomic counters. Hashes represent fields of a small record. Sets store unique members, while sorted sets associate members with scores and can support ranking or time-window calculations. Lists and streams can support message workflows, although a dedicated broker may be a better fit for some systems.

A rate limiter can count requests for a user or IP address during a time window and set an expiry on the counter. Incrementing a key and setting its TTL must be designed to avoid race conditions; use atomic operations or a Lua script when multiple commands must behave as one operation.

A fixed-window limiter is simple but may allow bursts at window boundaries. Sliding-window and token-bucket designs have different trade-offs. Decide what identity to limit and how trusted proxies affect IP extraction. Do not blindly trust an arbitrary forwarded-for header from the public internet. Redis still uses network connections and shared server resources, so set timeouts, plan memory limits and monitor evictions.
                """,
                [
                    ("Which Redis structure stores unique members?", "Set", ["List", "Set", "String only"]),
                    ("Why should a rate-limit counter usually expire?", "To remove old window state automatically", ["To remove old window state automatically", "To delete the user", "To rotate a password"]),
                    ("What is a race condition in a multi-command limiter?", "Concurrent requests can interleave operations unexpectedly", ["Redis changes Python syntax", "Concurrent requests can interleave operations unexpectedly", "The browser loses CSS"]),
                    ("Why is blindly trusting X-Forwarded-For dangerous?", "Clients may spoof it unless trusted proxies are configured", ["It is always encrypted", "Clients may spoof it unless trusted proxies are configured", "It is a SQL constraint"]),
                    ("What Redis signals should be monitored?", "Memory, latency, errors and evictions", ["Only source-code line count", "Memory, latency, errors and evictions", "Only browser viewport size"]),
                ],
                [
                    "Implement a fixed-window request counter with expiry and document its burst limitation.",
                    "Design a Redis key scheme for per-user and per-IP rate limits.",
                    "Describe how the API should behave when Redis is unavailable or evicts a key.",
                ],
            ),
            _lesson(
                "Background jobs, idempotency and retry policies",
                "Move long-running operations out of request handlers and recover safely from failures.",
                r"""
A background job is work performed outside the immediate HTTP response cycle. Examples include sending email, generating a large report, processing an uploaded file or synchronizing data with an external provider. The API can validate the request, create a job record, enqueue a message and return `202 Accepted` with a job identifier. A worker consumes the message and performs the work independently.

A worker may crash after performing a side effect but before acknowledging the message. A message may be delivered again, an external service can time out, and jobs can become stuck. Therefore, job handlers should be idempotent wherever possible. An idempotency key or unique operation record can prevent repeated delivery from creating duplicate charges or reports.

Retries should be limited and reserved for transient failures. Use exponential backoff with jitter to avoid synchronized retry storms. Permanent validation failures should move to a failed state rather than retrying forever. A dead-letter queue or failure table can preserve messages for inspection. Track status, attempt count, last error and timestamps, but do not expose internal stack traces to ordinary clients.
                """,
                [
                    ("What status code commonly indicates accepted background work?", "202", ["200", "202", "404"]),
                    ("Why should a job handler be idempotent?", "A message may be delivered more than once", ["A message may be delivered more than once", "Workers never fail", "It disables retries"]),
                    ("Which failures are usually appropriate for retry?", "Transient failures", ["Every validation error", "Transient failures", "Every authorization denial"]),
                    ("What is exponential backoff?", "Increasing delay between repeated attempts", ["Increasing delay between repeated attempts", "Increasing password length", "Reducing table columns"]),
                    ("What can a dead-letter queue hold?", "Messages that repeatedly fail processing", ["Messages that repeatedly fail processing", "Only successful HTTP responses", "Schema metadata"]),
                ],
                [
                    "Design a job state machine with queued, running, succeeded and failed states.",
                    "Implement an idempotency check for a report job using a unique operation ID.",
                    "Define retry limits for a provider timeout and a permanent invalid-input error.",
                ],
            ),
            _lesson(
                "Message brokers, RabbitMQ and delivery guarantees",
                "Understand producers, consumers, acknowledgements and at-least-once delivery.",
                r"""
A message broker decouples the service that produces work from the service that processes it. A producer publishes a message; a consumer receives it and performs the work. RabbitMQ is commonly used for task distribution and routing. Kafka is often used as a durable event log and streaming platform. These tools have different models and operational trade-offs.

In RabbitMQ, an exchange routes messages to queues according to bindings and routing rules. A consumer typically acknowledges a message after successful processing. If the consumer crashes before acknowledgement, the broker may deliver the message again. This is an at-least-once delivery model, so duplicate handling is essential. Acknowledging before performing the work risks losing the task if the worker then crashes.

Queue depth, message age, consumer throughput, retry count and dead-letter volume are important operational signals. A growing queue may indicate that producers create work faster than workers can process it. Add backpressure, scale workers carefully and protect downstream dependencies. More consumers can also increase database connections and external API traffic.

Messages should contain a stable identifier and only the data needed to perform the job. Avoid putting secrets or large files directly in messages; store large payloads and send a reference. Version message schemas so old and new workers can coexist during deployments.
                """,
                [
                    ("What is a producer?", "A component that publishes messages", ["A component that publishes messages", "A database index", "A reverse proxy"]),
                    ("Why can RabbitMQ redeliver a message?", "It was not acknowledged before a failure", ["It was not acknowledged before a failure", "Queues only store duplicates", "The broker always runs every task twice"]),
                    ("What does at-least-once delivery imply?", "Consumers should handle duplicate messages", ["Consumers should handle duplicate messages", "Messages can never be lost", "No acknowledgement is required"]),
                    ("What can growing queue depth indicate?", "Consumers process more slowly than producers publish", ["Consumers process more slowly than producers publish", "A frontend CSS bug", "Missing database primary keys"]),
                    ("What should a message contain for large file processing?", "A stable reference to the stored file", ["The entire file in every message", "A stable reference to the stored file", "A plaintext password"]),
                ],
                [
                    "Draw a producer-broker-worker flow for sending course-completion emails.",
                    "Explain what happens if a worker crashes before and after acknowledging a message.",
                    "Define monitoring alerts for queue depth, oldest-message age and dead-letter count.",
                ],
            ),
        ],
    },
])

ADVANCED_TOPICS.append(
    {
        "name": "Backend Architecture and Production Engineering",
        "lessons": [
            _lesson(
                "Layered architecture: routes, services, repositories and schemas",
                "Separate HTTP transport, use-case logic, persistence and public data contracts.",
                r"""
Layered architecture separates responsibilities so that a change in one area does not unnecessarily affect every other area. The API or controller layer understands HTTP: methods, path parameters, authentication context and response codes. The service layer implements use cases such as enrolling a user in a course. The repository layer handles persistence queries. Schemas or DTOs define the shape of data entering and leaving the application.

A typical request flow is: the route validates input, resolves the current identity, calls a service, the service checks business rules and uses a repository, and the route translates the result to an HTTP response. The service should not need to import Flask's `request` or FastAPI's `HTTPException`; framework-specific concerns belong at the edge.

This separation improves testing. A service can be tested with a fake repository without starting a web server. A route test can focus on HTTP behavior. A repository integration test can verify SQL behavior against a test database. However, layers should not become ceremony. For a small application, a few clearly separated modules may be enough. Add abstractions when they create meaningful flexibility or testability.

Avoid passing an entire request object deep into business logic. Pass explicit values or a validated command object. Avoid returning ORM models directly from every service if doing so couples API responses to persistence details. Define stable application contracts where the complexity warrants them.
                """,
                [
                    ("What should the route layer primarily handle?", "HTTP input and output translation", ["HTTP input and output translation", "All SQL optimization", "Docker image building"]),
                    ("What belongs in a service layer?", "Use-case coordination and business rules", ["Use-case coordination and business rules", "Only URL parsing", "Only CSS rendering"]),
                    ("What is a repository responsible for?", "Persistence operations", ["Persistence operations", "Browser routing", "JWT signing keys only"]),
                    ("Why use DTOs or schemas?", "To define explicit input and output contracts", ["To expose every ORM field", "To define explicit input and output contracts", "To replace transactions"]),
                    ("Should a service depend directly on Flask request?", "Usually no, framework concerns should stay at the edge", ["Yes, always", "Usually no, framework concerns should stay at the edge", "Only for SELECT"]),
                ],
                [
                    "Refactor one endpoint into route, service and repository functions without changing its behavior.",
                    "Write a service unit test using a fake repository and no Flask test client.",
                    "Define request and response schemas for a course enrollment use case.",
                ],
            ),
            _lesson(
                "Domain rules, transactions and consistency across use cases",
                "Keep business invariants correct when multiple records and concurrent requests are involved.",
                r"""
A domain rule describes what must be true in the business, not merely what a form allows. For example, a student cannot enroll in a private course without an invitation; a seat limit cannot be exceeded; and a completed payment cannot be charged again for the same order. Enforce these rules in the use case and, where possible, support them with database constraints and transactions.

Consider two users trying to claim the final available seat. A Python check that reads `available_seats == 1` followed by a later decrement is not sufficient under concurrency: both requests may observe one seat. Use a transaction and an atomic database operation, a row lock or an appropriate uniqueness/constraint strategy. The exact approach depends on the database and isolation level. Learn to reason about concurrent interleavings rather than assuming requests execute one at a time.

External side effects create another consistency problem. A database transaction cannot atomically commit both a local row and a remote payment operation. Use provider idempotency keys, explicit payment states, reconciliation and sometimes an outbox pattern. The outbox pattern writes an event into the same database transaction as the business change; a separate publisher later sends the event to a broker. This reduces the risk of committing data but losing the corresponding message.

Document invariants and test them with concurrent or failure-oriented scenarios. A successful happy-path test does not prove that a business rule survives races or retries.
                """,
                [
                    ("Why is a Python check followed by a later update unsafe for a scarce resource?", "Concurrent requests can both pass the check", ["Concurrent requests can both pass the check", "Python always executes requests serially", "The ORM disables transactions"]),
                    ("What should protect multi-row business changes?", "A suitable database transaction and constraints", ["A frontend button", "A suitable database transaction and constraints", "A log message"]),
                    ("Why use a provider idempotency key?", "To prevent duplicate external side effects on retries", ["To prevent duplicate external side effects on retries", "To encrypt database rows", "To increase worker memory"]),
                    ("What does the outbox pattern help coordinate?", "A database state change and later message publication", ["A database state change and later message publication", "Frontend CSS and HTML", "Password hashing and TLS"]),
                    ("What should concurrency tests examine?", "Competing requests and failure/retry interleavings", ["Only the happy path", "Competing requests and failure/retry interleavings", "Only formatting"]),
                ],
                [
                    "Design enrollment so course capacity cannot be exceeded under concurrent requests.",
                    "Model payment states and an idempotency key so the same command cannot charge twice.",
                    "Draw an outbox flow for publishing a CourseCompleted event after a database transaction.",
                ],
            ),
            _lesson(
                "Observability: structured logs, metrics, tracing and health checks",
                "Operate a backend by measuring behavior and connecting failures across services.",
                r"""
Observability is the ability to infer what a system is doing from the signals it emits. The common pillars are logs, metrics and traces. Logs record individual events. Metrics are numeric measurements over time, such as request count, error rate, latency and queue depth. Distributed traces show how one request travels through multiple services and where time is spent.

Use structured logs with fields such as timestamp, level, request ID, route, status code and duration. Avoid logging secrets or unnecessary personal data. Metrics should use bounded labels: a label containing every user ID can create unbounded cardinality and overwhelm the monitoring system. Use histograms or latency percentiles to understand tail behavior; an average can hide a small number of extremely slow requests.

Health endpoints have different purposes. A liveness endpoint indicates whether the process is alive. A readiness endpoint indicates whether it should receive traffic, for example after critical initialization is complete. Do not make liveness depend on every optional downstream service, or a temporary outage can cause a restart storm. Readiness checks should not overload dependencies either.

A request ID or trace ID can connect logs from the API, worker and external integration. Monitor availability, latency and error rate. Alerts should identify actionable problems and have an owner and response procedure; too many noisy alerts train people to ignore them.
                """,
                [
                    ("What do logs primarily capture?", "Individual event records", ["Individual event records", "Only aggregate percentiles", "Schema migrations"]),
                    ("What do metrics represent?", "Numeric measurements over time", ["Numeric measurements over time", "Only source comments", "User passwords"]),
                    ("What can distributed tracing show?", "The path and timing of work across services", ["The path and timing of work across services", "The UI color palette", "Every database row"]),
                    ("What does readiness indicate?", "Whether an instance should receive traffic", ["Whether an instance should receive traffic", "Whether a developer is an admin", "Whether a Dockerfile is formatted"]),
                    ("Why avoid user_id as a metric label?", "It can create unbounded metric cardinality", ["It can create unbounded metric cardinality", "It disables authentication", "It makes logs unreadable"]),
                ],
                [
                    "Add request ID and duration to structured logs for an API request.",
                    "Define metrics for latency, error rate, connection-pool saturation and queue age.",
                    "Design separate liveness and readiness checks and explain what each should verify.",
                ],
            ),
            _lesson(
                "Performance, connection pools and capacity planning",
                "Diagnose bottlenecks and scale workers without exhausting databases or external services.",
                r"""
Backend performance is a system property. A slow endpoint may be limited by Python CPU work, database query time, connection-pool waits, network latency, serialization, disk I/O or a third-party provider. Measure each part before optimizing. Profile CPU-heavy paths, inspect database query plans, record external call durations and compare p50, p95 and p99 latency. Tail latency matters because a small share of very slow requests can significantly affect user experience.

Database connection pools reuse established connections. If the pool is too small, requests wait for a connection. If every application worker has a very large pool, the database may be overwhelmed. Estimate total possible connections across API workers, background workers, scheduled jobs and administrative tools. Leave headroom for database maintenance and unexpected traffic.

Vertical scaling gives a process more resources; horizontal scaling adds instances. Horizontal scaling requires thinking about shared state, sessions, cache consistency, database capacity and load balancing. If uploaded files or user sessions live only on one instance's local filesystem or memory, requests routed to another instance may fail. Use shared durable storage or managed state where appropriate.

Caching, batching, pagination and asynchronous jobs can improve throughput, but each adds consistency or operational complexity. Define a target, measure a baseline, change one bottleneck and measure again. Do not optimize code paths that are not material to the system's latency or cost.
                """,
                [
                    ("Why measure p95 or p99 latency?", "To understand slow tail requests", ["To understand slow tail requests", "To count Python files", "To measure password entropy"]),
                    ("What can an oversized connection pool cause?", "Too many concurrent connections for the database", ["Too many concurrent connections for the database", "A smaller Docker image", "Automatic query caching"]),
                    ("What must be considered when scaling API instances horizontally?", "Shared state and downstream capacity", ["Only the CSS bundle", "Shared state and downstream capacity", "The order of imports"]),
                    ("What is a sensible optimization process?", "Measure, identify a bottleneck, change and measure again", ["Rewrite everything before measuring", "Measure, identify a bottleneck, change and measure again", "Add unlimited workers"]),
                    ("Why can local in-memory sessions fail behind a load balancer?", "Another instance may not have the same local state", ["Another instance may not have the same local state", "HTTP has no headers", "PostgreSQL cannot store sessions"]),
                ],
                [
                    "Estimate maximum database connections for three API instances and four workers per instance.",
                    "Create a performance investigation checklist for an endpoint with high p95 latency.",
                    "Identify what state in a monolith must move to shared storage before horizontal scaling.",
                ],
            ),
        ],
    }
)

BACKEND["topics"].extend(ADVANCED_TOPICS)

# Validate the complete object before it is imported by the seed runner.
def validate_seed(seed):
    required = {"name", "desc", "image_path", "image_name", "topics"}
    missing = required - set(seed)
    if missing:
        raise ValueError(f"Missing course keys: {sorted(missing)}")
    for topic in seed["topics"]:
        if not topic.get("name") or not isinstance(topic.get("lessons"), list):
            raise ValueError(f"Invalid topic: {topic!r}")
        for lesson in topic["lessons"]:
            for key in ("name", "desc", "content", "exercise"):
                if key not in lesson:
                    raise ValueError(f"Missing {key!r} in lesson {lesson.get('name')!r}")
            if len(lesson["name"]) > 150:
                raise ValueError(f"Lesson name is too long: {lesson['name']!r}")
            for question in lesson["exercise"]["questions"]:
                if question["right_answer"] not in question["variants"]:
                    raise ValueError(f"Correct answer is missing from variants in {lesson['name']!r}")

validate_seed(BACKEND)

if __name__ == "__main__":
    lessons = [lesson for topic in BACKEND["topics"] for lesson in topic["lessons"]]
    print(
        f"Course: {BACKEND['name']} | topics: {len(BACKEND['topics'])} "
        f"| lessons: {len(lessons)} "
        f"| questions: {sum(len(x['exercise']['questions']) for x in lessons)} "
        f"| tasks: {sum(len(x['exercise']['tasks']) for x in lessons)}"
    )
