# Pydantic Complete Guide

A practical guide to **Pydantic** for Python data validation, parsing, serialization, nested models, custom validators, and structured data handling.

> **Pydantic** is a Python library that uses Python type annotations to validate, parse, and serialize data.

---

## Table of Contents

1. [Why Pydantic?](#why-pydantic)
2. [Installation](#installation)
3. [Basic Model](#basic-model)
4. [Type Annotations](#type-annotations)
5. [Required and Optional Fields](#required-and-optional-fields)
6. [Field](#field)
7. [Default Values and Default Factories](#default-values-and-default-factories)
8. [Common Pydantic Types](#common-pydantic-types)
9. [Validation and Type Coercion](#validation-and-type-coercion)
10. [Field Validators](#field-validators)
11. [Model Validators](#model-validators)
12. [Nested Models](#nested-models)
13. [Lists and Dictionaries of Models](#lists-and-dictionaries-of-models)
14. [Model Configuration](#model-configuration)
15. [Serialization](#serialization)
16. [Validation from Dictionaries / JSON](#validation-from-dictionaries--json)
17. [Computed Fields](#computed-fields)
18. [Aliases](#aliases)
19. [Strict Validation](#strict-validation)
20. [Enums and Literal](#enums-and-literal)
21. [Constraints](#constraints)
22. [Custom Types](#custom-types)
23. [Error Handling](#error-handling)
24. [Pydantic vs Dataclasses](#pydantic-vs-dataclasses)
25. [Pydantic vs Manual Validation](#pydantic-vs-manual-validation)
26. [Real-World Example](#real-world-example)
27. [FastAPI Usage](#fastapi-usage)
28. [Best Practices](#best-practices)
29. [Quick Reference](#quick-reference)

---

## Why Pydantic?

When data comes from users, APIs, JSON files, databases, or external services, you cannot always trust its structure.

Without Pydantic:

```python
user = {
    "name": "Manan",
    "age": "21"
}

if not isinstance(user["name"], str):
    raise ValueError("Invalid name")

if not isinstance(user["age"], int):
    raise ValueError("Invalid age")
```

With Pydantic:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Satyam", age="21")

print(user)
print(user.age)
```

Pydantic can validate and parse the input according to the model definition.

### Main benefits

- Type validation
- Data parsing
- Clear schemas
- Nested validation
- Custom validation logic
- Serialization
- Helpful validation errors
- JSON support
- Excellent integration with FastAPI
- IDE/type-checker friendly

---

# Installation

Install Pydantic:

```bash
pip install pydantic
```

Check the version:

```bash
pip show pydantic
```

This guide primarily uses **Pydantic v2** syntax.

---

# Basic Model

The central concept in Pydantic is `BaseModel`.

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(
    name="Satyam",
    age=21
)

print(user)
```

Output:

```text
name='Satyam' age=21
```

A Pydantic model describes the expected structure of data.

---

# Type Annotations

Pydantic uses Python type annotations.

```python
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float
    quantity: int
    available: bool
```

Example:

```python
product = Product(
    name="Laptop",
    price=55000,
    quantity=2,
    available=True
)
```

Common types:

```python
str
int
float
bool
list
dict
tuple
set
```

You can also use modern typing syntax:

```python
from typing import Optional

class User(BaseModel):
    name: str
    age: int | None = None
```

---

# Required and Optional Fields

## Required field

A field without a default value is required.

```python
class User(BaseModel):
    name: str
    age: int
```

This requires both:

```python
User(name="Satyam", age=21)
```

---

## Optional field

```python
class User(BaseModel):
    name: str
    age: int | None = None
```

Now this is valid:

```python
User(name="Satyam")
```

Important:

```python
age: int | None
```

means the value can be `int` or `None`, but does not by itself provide a default value.

Usually, when a field should be optional in input, use:

```python
age: int | None = None
```

---

# Field

`Field()` allows you to add metadata, defaults, descriptions, constraints, aliases, and other configuration.

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(gt=0)
```

Example:

```python
user = User(name="Satyam", age=21)
```

---

## Common Field Constraints

```python
Field(
    min_length=3,
    max_length=50,
    gt=0,
    ge=0,
    lt=100,
    le=100,
    description="User age"
)
```

Meaning:

| Constraint | Meaning |
|---|---|
| `min_length` | Minimum string/list length |
| `max_length` | Maximum string/list length |
| `gt` | Greater than |
| `ge` | Greater than or equal |
| `lt` | Less than |
| `le` | Less than or equal |
| `description` | Documentation/schema description |
| `default` | Default value |
| `default_factory` | Dynamically generated default |

Example:

```python
class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    marks: int = Field(ge=0, le=100)
```

---

# Default Values and Default Factories

## Default value

```python
class User(BaseModel):
    name: str
    active: bool = True
```

```python
user = User(name="Satyam")

print(user.active)
```

Output:

```text
True
```

---

## Default factory

Use `default_factory` when a new value should be generated for each model instance.

```python
from uuid import uuid4
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str
    user_id: str = Field(default_factory=lambda: str(uuid4()))
```

Each instance gets its own generated ID.

---

# Common Pydantic Types

## Email

```python
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    email: EmailStr
```

You may need:

```bash
pip install email-validator
```

---

## URL

```python
from pydantic import BaseModel, AnyUrl

class Website(BaseModel):
    url: AnyUrl
```

---

## UUID

```python
from uuid import UUID
from pydantic import BaseModel

class User(BaseModel):
    id: UUID
```

---

## Date and datetime

```python
from datetime import date, datetime
from pydantic import BaseModel

class Event(BaseModel):
    event_date: date
    created_at: datetime
```

---

# Validation and Type Coercion

Pydantic can parse compatible input types.

```python
class User(BaseModel):
    age: int

user = User(age="21")

print(user.age)
print(type(user.age))
```

Depending on the input and Pydantic's validation rules, compatible values can be converted.

For APIs, this is useful because JSON data often arrives as strings or generic JSON values.

However, when strict input is required, use strict types or strict configuration.

---

# Field Validators

A field validator allows custom validation for one or more fields.

In Pydantic v2:

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, value):
        if len(value) < 3:
            raise ValueError("Username must contain at least 3 characters")

        return value
```

Usage:

```python
user = User(username="Satyam")
```

Invalid:

```python
user = User(username="ab")
```

---

## `mode="before"`

Runs before Pydantic's normal parsing/validation for the field.

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    age: int

    @field_validator("age", mode="before")
    @classmethod
    def clean_age(cls, value):
        if isinstance(value, str):
            value = value.strip()

        return value
```

---

## `mode="after"`

Runs after the field has been validated.

```python
class User(BaseModel):
    age: int

    @field_validator("age", mode="after")
    @classmethod
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("Age must be at least 18")

        return value
```

---

## Validating Multiple Fields

```python
class User(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name", "last_name")
    @classmethod
    def validate_name(cls, value):
        return value.strip()
```

---

# Model Validators

A model validator is useful when validation depends on multiple fields.

```python
from pydantic import BaseModel, model_validator

class User(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self
```

This is different from a field validator because the validation needs both fields.

---

## Model Validator with `mode="before"`

Use this when you need to inspect or transform raw input before normal model validation.

```python
class User(BaseModel):
    name: str
    age: int

    @model_validator(mode="before")
    @classmethod
    def preprocess(cls, data):
        if isinstance(data, dict):
            data["name"] = data["name"].strip()

        return data
```

---

# Field Validator vs Model Validator

| Feature | Field Validator | Model Validator |
|---|---|---|
| Validates | One or more fields | Whole model |
| Access to all fields | Usually not the main purpose | Yes |
| Cross-field validation | Not ideal | Excellent |
| Pydantic v2 decorator | `@field_validator` | `@model_validator` |
| Common use | Validate email/name/age | Password confirmation, date ranges |

### Rule of thumb

Use:

```python
@field_validator
```

when the logic belongs to a particular field.

Use:

```python
@model_validator
```

when the logic depends on multiple fields or the complete model.

---

# Nested Models

Pydantic models can contain other Pydantic models.

```python
from pydantic import BaseModel

class Address(BaseModel):
    city: str
    country: str

class User(BaseModel):
    name: str
    age: int
    address: Address
```

Usage:

```python
user = User(
    name="Satyam",
    age=21,
    address={
        "city": "Sitamarhi",
        "country": "India"
    }
)
```

Pydantic validates the nested object as an `Address`.

---

## Multiple Levels of Nesting

```python
class Company(BaseModel):
    name: str

class Employee(BaseModel):
    name: str
    company: Company

class Response(BaseModel):
    employee: Employee
```

This is useful for complex API request/response schemas.

---

# Lists and Dictionaries of Models

## List of models

```python
class Item(BaseModel):
    name: str
    price: float

class Order(BaseModel):
    items: list[Item]
```

Input:

```python
order = Order(
    items=[
        {"name": "Laptop", "price": 55000},
        {"name": "Mouse", "price": 500}
    ]
)
```

---

## Dictionary

```python
class Config(BaseModel):
    settings: dict[str, str]
```

---

# Model Configuration

Pydantic v2 uses `ConfigDict`.

```python
from pydantic import BaseModel, ConfigDict

class User(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    name: str
```

Now whitespace can be stripped from string values according to the configured behavior.

---

## Common Configuration Options

### Validate assignment

```python
class User(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    age: int
```

This enables validation when an existing model attribute is reassigned.

---

### Extra fields

You can control unknown fields.

```python
class User(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
```

Then unexpected fields are rejected.

Options include:

```python
extra="ignore"
extra="allow"
extra="forbid"
```

---

# Serialization

Serialization means converting a Pydantic model into data such as a dictionary or JSON.

## `model_dump()`

```python
user = User(name="Satyam", age=21)

data = user.model_dump()

print(data)
```

Example result:

```python
{
    "name": "Satyam",
    "age": 21
}
```

---

## `model_dump_json()`

```python
json_data = user.model_dump_json()

print(json_data)
```

This produces JSON text.

---

## Include fields

```python
user.model_dump(include={"name"})
```

---

## Exclude fields

```python
user.model_dump(exclude={"age"})
```

---

## Exclude unset fields

```python
user.model_dump(exclude_unset=True)
```

---

## Exclude `None`

```python
user.model_dump(exclude_none=True)
```

---

# Validation from Dictionaries / JSON

## `model_validate()`

Use it when you already have Python data such as a dictionary.

```python
data = {
    "name": "Satyam",
    "age": 21
}

user = User.model_validate(data)
```

---

## `model_validate_json()`

Use it when the input is JSON text.

```python
json_data = '{"name": "Satyam", "age": 21}'

user = User.model_validate_json(json_data)
```

---

# Serialization vs Validation

These are opposite directions.

```text
External data
     |
     v
model_validate()
     |
     v
Pydantic Model
     |
     v
model_dump()
     |
     v
Python dict
```

And:

```text
Pydantic Model
     |
     v
model_dump_json()
     |
     v
JSON
```

---

# Computed Fields

A computed field is derived from other model data.

```python
from pydantic import BaseModel, computed_field

class Product(BaseModel):
    price: float
    quantity: int

    @computed_field
    @property
    def total(self) -> float:
        return self.price * self.quantity
```

Usage:

```python
product = Product(price=100, quantity=3)

print(product.total)
```

Output:

```text
300.0
```

Computed fields can also participate in serialization.

---

# Aliases

Aliases allow a Python field name to differ from the input/output field name.

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    user_name: str = Field(alias="userName")
```

Input:

```python
user = User(userName="Satyam")
```

To serialize using aliases:

```python
user.model_dump(by_alias=True)
```

This is particularly useful when working with APIs that use naming conventions such as camelCase.

---

# Strict Validation

Sometimes automatic conversion is not desirable.

Pydantic provides strict types.

```python
from pydantic import BaseModel, StrictInt

class User(BaseModel):
    age: StrictInt
```

Now a string such as:

```python
"21"
```

is not treated as an integer.

You can also use strict configuration where appropriate.

---

# Enums and Literal

## Enum

```python
from enum import Enum
from pydantic import BaseModel

class Role(str, Enum):
    ADMIN = "admin"
    USER = "user"

class User(BaseModel):
    role: Role
```

Valid:

```python
User(role="admin")
```

---

## Literal

```python
from typing import Literal
from pydantic import BaseModel

class User(BaseModel):
    role: Literal["admin", "user"]
```

Only the specified values are accepted.

---

# Constraints with `Annotated`

Modern Python typing can be combined with Pydantic constraints.

```python
from typing import Annotated
from pydantic import BaseModel, Field

class User(BaseModel):
    username: Annotated[str, Field(min_length=3)]
    age: Annotated[int, Field(ge=18)]
```

This is useful when you want reusable or expressive type definitions.

---

# Custom Types

You can build reusable validation types.

For example:

```python
from typing import Annotated
from pydantic import BaseModel, Field

Username = Annotated[
    str,
    Field(min_length=3, max_length=30)
]

class User(BaseModel):
    username: Username
```

Now multiple models can reuse the same validation rules.

---

# Error Handling

Invalid data raises `ValidationError`.

```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    name: str
    age: int

try:
    user = User(name="Satyam", age="invalid")
except ValidationError as e:
    print(e)
```

You can inspect structured errors:

```python
try:
    User(name="Satyam", age="invalid")
except ValidationError as e:
    print(e.errors())
```

This is especially useful in APIs because validation errors can be converted into structured HTTP responses.

---

# Pydantic vs Manual Validation

### Manual validation

```python
if not isinstance(data["age"], int):
    raise ValueError("Age must be an integer")

if data["age"] < 18:
    raise ValueError("Age must be at least 18")
```

As the application grows, manual validation becomes repetitive.

### Pydantic

```python
class User(BaseModel):
    age: int = Field(ge=18)
```

The validation rules are declared close to the data schema.

---

# Pydantic vs Dataclasses

Python dataclasses primarily provide convenient classes for storing structured data.

Pydantic adds:

- Runtime validation
- Parsing
- Serialization
- JSON schema generation
- Validation errors
- Nested validation
- API-oriented functionality

Example dataclass:

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
```

Pydantic:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```

Type annotations in a dataclass do not provide the same runtime validation behavior as Pydantic.

---

# Real-World Example

Here is a more realistic API-style schema.

```python
from datetime import date
from typing import Literal

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)


class Address(BaseModel):
    city: str = Field(min_length=2)
    country: str = Field(min_length=2)


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(ge=18, le=100)
    role: Literal["user", "admin"] = "user"
    address: Address

    @field_validator("username")
    @classmethod
    def clean_username(cls, value: str) -> str:
        return value.strip().lower()


class OrderItem(BaseModel):
    product_name: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


class Order(BaseModel):
    user: UserCreate
    items: list[OrderItem]
    order_date: date

    @model_validator(mode="after")
    def validate_order(self):
        if not self.items:
            raise ValueError("Order must contain at least one item")

        return self
```

This demonstrates:

- `BaseModel`
- Nested models
- `Field`
- `EmailStr`
- `Literal`
- Field validation
- Model validation
- Lists of nested models
- Date parsing
- Business rules

---

# FastAPI Usage

Pydantic is heavily used with FastAPI for request and response models.

Example:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class User(BaseModel):
    name: str
    age: int


@app.post("/users")
def create_user(user: User):
    return user
```

A request such as:

```json
{
    "name": "Satyam",
    "age": 21
}
```

is validated against the `User` model.

This gives your API:

- Input validation
- Structured request data
- Automatic API documentation
- Type-safe endpoint definitions
- Consistent response schemas

---

# JSON Schema

Pydantic can generate JSON Schema from a model.

```python
class User(BaseModel):
    name: str
    age: int

schema = User.model_json_schema()

print(schema)
```

This is useful for:

- API documentation
- OpenAPI
- Frontend/backend contracts
- Schema-based tooling
- Data validation systems

---

# Useful Pydantic v2 Methods

| Method | Purpose |
|---|---|
| `model_validate()` | Validate Python data |
| `model_validate_json()` | Validate JSON |
| `model_dump()` | Convert model to dictionary |
| `model_dump_json()` | Convert model to JSON |
| `model_json_schema()` | Generate JSON Schema |
| `model_copy()` | Create a model copy |

Example:

```python
user_copy = user.model_copy()
```

---

# Pydantic v1 vs v2

If you find older tutorials, you may see APIs such as:

```python
.parse_obj()
.dict()
.json()
@validator
@root_validator
```

Pydantic v2 generally uses:

```python
.model_validate()
.model_dump()
.model_dump_json()
@field_validator
@model_validator
```

### Common migration mapping

| Older API | Pydantic v2 |
|---|---|
| `parse_obj()` | `model_validate()` |
| `parse_raw()` | `model_validate_json()` |
| `dict()` | `model_dump()` |
| `json()` | `model_dump_json()` |
| `schema()` | `model_json_schema()` |
| `@validator` | `@field_validator` |
| `@root_validator` | `@model_validator` |

When starting a new project, prefer the Pydantic v2 API.

---

# Best Practices

## 1. Use models at application boundaries

Validate data when it enters your application:

```text
Request
  ↓
Pydantic Model
  ↓
Business Logic
  ↓
Database
```

---

## 2. Keep validation close to the schema

Instead of scattering validation throughout your code:

```python
if ...
if ...
if ...
```

define appropriate rules in the model.

---

## 3. Use `Field` for simple constraints

```python
age: int = Field(ge=18)
```

Use validators for custom logic:

```python
@field_validator("username")
```

---

## 4. Use model validators for cross-field rules

For example:

```text
start_date < end_date
```

or:

```text
password == confirm_password
```

---

## 5. Prefer nested models for complex structures

Instead of:

```python
address: dict
```

prefer:

```python
address: Address
```

when the structure is known.

---

## 6. Use strict validation when necessary

If automatic type conversion could hide invalid data, use strict types/configuration.

---

## 7. Separate request and response models

For APIs:

```python
class UserCreate(BaseModel):
    name: str
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
```

Do not expose sensitive input fields unnecessarily.

---

# Quick Reference

## Basic model

```python
class User(BaseModel):
    name: str
    age: int
```

## Field

```python
age: int = Field(ge=18)
```

## Optional

```python
age: int | None = None
```

## Field validator

```python
@field_validator("name")
@classmethod
def validate_name(cls, value):
    return value.strip()
```

## Model validator

```python
@model_validator(mode="after")
def validate_model(self):
    return self
```

## Nested model

```python
class User(BaseModel):
    address: Address
```

## Dictionary

```python
model.model_dump()
```

## JSON

```python
model.model_dump_json()
```

## Validate dictionary

```python
User.model_validate(data)
```

## Validate JSON

```python
User.model_validate_json(json_data)
```

## Schema

```python
User.model_json_schema()
```

## Computed field

```python
@computed_field
@property
def total(self):
    return self.price * self.quantity
```

---

# Mental Model

The easiest way to remember Pydantic is:

```text
                 PYDANTIC
                    │
        ┌───────────┴───────────┐
        │                       │
    Validation               Parsing
        │                       │
        ├── Types               ├── dict → Model
        ├── Field              ├── JSON → Model
        ├── Field Validator    └── Nested data
        └── Model Validator
                    │
                    ▼
               Pydantic Model
                    │
        ┌───────────┴───────────┐
        │                       │
   Serialization            Schema
        │                       │
        ├── model_dump()        └── JSON Schema
        └── model_dump_json()
```

---

# When Should You Use Pydantic?

Pydantic is especially useful when building:

- REST APIs
- FastAPI applications
- AI/LLM applications
- RAG systems
- Configuration systems
- Data-processing pipelines
- ETL applications
- CLI applications
- Microservices
- JSON-based integrations

For AI applications, Pydantic is particularly useful for defining structured inputs and outputs from LLM-related workflows.

---

# Summary

Pydantic provides a clean way to define **what data your application expects** and automatically validate that data.

The core concepts to learn first are:

1. `BaseModel`
2. Type annotations
3. `Field`
4. Optional/default fields
5. `field_validator`
6. `model_validator`
7. Nested models
8. `model_validate`
9. `model_dump`
10. `model_dump_json`
11. `ConfigDict`
12. `ValidationError`
13. JSON Schema
14. Computed fields
15. Aliases
16. Strict validation

Once these concepts are clear, Pydantic becomes much easier to use in FastAPI, backend systems, and AI/LLM applications.

---

## License

This documentation is provided for learning and reference purposes.
