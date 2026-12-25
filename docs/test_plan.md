# ShopSphere QA Test Plan

## Objective
Verify critical customer and administrator workflows of the ShopSphere demo
e-commerce application, with emphasis on API behavior, business rules, data
integrity, validation, and access control.

## Scope
- Registration and login
- Product catalogue, search, filters, sorting, and details
- Cart add, update, remove, and totals
- Checkout, payment status, inventory reduction
- Order listing and order details
- Admin product creation and stock updates
- API validation and authorization responses

## Test types
Functional, smoke, regression, positive, negative, boundary-value, API,
database learning exercises, and later UI automation.

## Environment
Local Windows development environment; Python virtual environment; FastAPI;
SQLite database; pytest; Postman. No real payment gateway is used.

## Entry criteria
- Dependencies installed
- Application starts successfully
- Test database can be initialized
- Test data is available

## Exit criteria
- Planned test cases executed and results recorded
- Critical failures investigated
- Automated suite run and result captured
- Known limitations documented

## Risks
Demo authentication is intentionally simplified. The app is not production-ready.
SQLite is used to keep local setup simple; MySQL validation is a later learning
stage. Payment, refunds, shipping, and concurrency are simulated or out of scope.
