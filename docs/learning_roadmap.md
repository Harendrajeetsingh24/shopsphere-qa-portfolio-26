# Progressive Learning Roadmap

This repository is supplied as a complete starting codebase. The learning goal is
to understand, execute, challenge, and extend it rather than merely upload it.

## Stage 1 – Domain and manual QA
Understand the customer purchase journey, business rules, test plan, and manual
test cases. Execute selected cases manually through Swagger UI or Postman.

## Stage 2 – API fundamentals and Postman
Learn HTTP methods, status codes, headers, JSON, query parameters, authentication,
and request/response validation. Import the Postman collection and run each request.

## Stage 3 – Python API automation
Understand each API test, fixture, assertion, test isolation, and negative case.
Then create a separate Requests-based suite against the running server.

## Stage 4 – pytest
Learn discovery, fixtures, parametrization, markers, setup/teardown, and reports.
Run the suite and explain why each assertion exists.

## Stage 5 – Database testing
Study the schema and relationships. Move the application to MySQL as a guided
extension; write SELECT/JOIN queries to verify cart, order, payment, and stock data.

## Stage 6 – Playwright
Build a small browser UI or use a suitable training UI, then automate login,
product search, cart, and checkout. The current project is API-first and does not
pretend to include completed UI automation.

## Stage 7 – CI and professional workflow
Understand the GitHub Actions workflow, run tests on a branch, inspect failures,
and learn pull requests and defect traceability.

## Completion rule
For every stage, keep notes on what you learned, run the tests yourself, and add
evidence only when it is genuine. In interviews, describe exactly what you built
and what remains a learning extension.
