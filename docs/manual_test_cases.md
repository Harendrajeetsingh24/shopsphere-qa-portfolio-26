# Manual Test Cases

Record actual result, status, tester, date, and evidence after executing each case.
Do not mark a case Pass before running it.

| ID | Module | Scenario | Expected result | Type |
|---|---|---|---|---|
| SS-001 | Auth | Login with valid customer credentials | 200 and bearer token | Positive |
| SS-002 | Auth | Login with incorrect password | 401 | Negative |
| SS-003 | Auth | Register with valid details | 201 and customer created | Positive |
| SS-004 | Auth | Register duplicate email | 409 conflict | Negative |
| SS-005 | Products | View product catalogue | 200 and product list | Positive |
| SS-006 | Products | Search for keyboard | Matching product returned | Positive |
| SS-007 | Products | Filter by category | Only matching category returned | Positive |
| SS-008 | Products | Sort by ascending price | Prices are ascending | Positive |
| SS-009 | Products | Request unknown product ID | 404 | Negative |
| SS-010 | Cart | Read cart without token | 401 | Negative |
| SS-011 | Cart | Add available product | 201 and item appears in cart | Positive |
| SS-012 | Cart | Add quantity greater than stock | 409 | Negative |
| SS-013 | Cart | Add out-of-stock product | 409 | Negative |
| SS-014 | Cart | Update item quantity | Quantity is updated | Positive |
| SS-015 | Cart | Remove cart item | 204 and item is absent | Positive |
| SS-016 | Checkout | Checkout with empty cart | 400 | Negative |
| SS-017 | Checkout | Checkout with valid cart and demo card | Order created; payment paid | Positive |
| SS-018 | Checkout | Checkout with cash on delivery | Order created; payment pending | Positive |
| SS-019 | Inventory | Complete purchase | Stock reduced by purchased quantity | Positive |
| SS-020 | Orders | Customer views own order | 200 and correct order details | Positive |
| SS-021 | Admin | Customer creates product | 403 forbidden | Negative |
| SS-022 | Admin | Admin creates product | 201 | Positive |
| SS-023 | Admin | Admin sets negative stock | 422 validation error | Boundary |
| SS-024 | Registration | Password shorter than 8 characters | 422 validation error | Boundary |
| SS-025 | Cart | Quantity is zero | 422 validation error | Boundary |
