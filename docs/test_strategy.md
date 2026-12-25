# ShopSphere Test Strategy

## Design techniques
- Equivalence partitioning for valid and invalid email/password inputs.
- Boundary-value analysis for quantity, stock, price, and field lengths.
- Positive and negative testing for customer and admin workflows.
- State-transition thinking for cart, order, payment, and inventory states.
- Regression testing after changes to business logic.

## Automation approach
- FastAPI provides the local API under test.
- pytest organizes test functions, fixtures, and parametrized checks.
- TestClient exercises HTTP endpoints without an external server process.
- Each test uses an isolated temporary SQLite database.
- Assertions validate status codes and response payloads.

## Future learning extensions
1. Replace SQLite with MySQL and write independent SQL data checks.
2. Add Requests-based black-box API tests against a running server.
3. Add Playwright UI tests when a browser UI is added.
4. Add API schema/contract validation.
5. Add richer HTML reports and test evidence.
6. Improve CI with report artifacts and clear pipeline stages.
7. Explore secure authentication, payment sandboxing, and concurrency testing.

Do not claim a future extension as completed until you implement, run, and understand it.
