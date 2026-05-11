# API Test Automation Project

![API Tests](https://github.com/OleksandrPohorielov/api-test-automation/actions/workflows/tests.yml/badge.svg)

## Overview

This project contains automated API tests for the public JSONPlaceholder REST API.

The goal of this project is to demonstrate API test automation skills using Python, pytest, requests, and GitHub Actions.

JSONPlaceholder is a fake online REST API for testing and prototyping. It supports common HTTP methods such as GET, POST, PUT, and DELETE.

## Tech Stack

- Python
- pytest
- requests
- Git
- GitHub Actions
- VS Code

## Tested API

```text
https://jsonplaceholder.typicode.com
```

Main tested resources:

```text
/posts
/users
```

## Test Coverage

The project includes automated tests for:

- Get all posts
- Get single post
- Create post
- Update post
- Delete post
- Invalid post ID negative scenario
- Response status code validation
- Response body structure validation
- Response time validation
- Get all users
- Get single user
- Invalid user ID negative scenario
- Basic email format validation

## Project Structure

```text
api-test-automation/
├── tests/
│   ├── conftest.py
│   ├── test_posts.py
│   └── test_users.py
├── requirements.txt
├── pytest.ini
├── README.md
├── .gitignore
└── .github/
    └── workflows/
        └── tests.yml
```

## How to Run Tests Locally

Clone the repository:

```bash
git clone https://github.com/OleksandrPohorielov/api-test-automation.git
cd api-test-automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run all tests:

```bash
pytest
```

Run tests with verbose output:

```bash
pytest -v
```

Run smoke tests:

```bash
pytest -m smoke
```

Run negative tests:

```bash
pytest -m negative
```

Run performance tests:

```bash
pytest -m performance
```

## GitHub Actions

GitHub Actions is configured to run automated tests on:

- push to `main`
- pull requests to `main`
- manual workflow dispatch

The workflow runs tests on:

- Python 3.11
- Python 3.12

## Notes

JSONPlaceholder simulates POST, PUT, and DELETE requests. The API returns successful responses, but the created, updated, or deleted data is not actually persisted on the server.

## What This Project Demonstrates

- API testing fundamentals
- HTTP methods: GET, POST, PUT, DELETE
- Status code validation
- JSON response body validation
- Negative test scenarios
- Response time checks
- pytest fixtures
- pytest markers
- pytest parametrization
- GitHub Actions CI setup
- Professional Git workflow