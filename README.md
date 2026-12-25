# ShopSphere – E-commerce QA Automation Portfolio

A self-contained, local e-commerce API and QA portfolio project. It models common
online-shopping workflows and demonstrates manual test design and API automation.

> **Important portfolio note:** This is a self-built learning project and a simulated
> application. It is not professional work experience, a real merchant, or a
> production-ready commerce system. Understand and execute the tests before
> describing them as your work.

## Business workflows
- Customer registration and login
- Product catalogue, search, category filter, price filter, and sorting
- Shopping cart add, quantity update, remove, and total calculation
- Checkout using simulated demo-card or cash-on-delivery methods
- Order history and order details
- Admin product creation and inventory updates
- Stock validation and role-based access checks

## Technology
- Python
- FastAPI
- SQLite (local persistence; MySQL is a future learning extension)
- pytest and FastAPI TestClient
- Postman collection
- GitHub Actions

## Requirements
- Python 3.10+
- Windows, macOS, or Linux
- pip

## Windows setup (PowerShell)

Open PowerShell in the extracted `ShopSphere-QA` directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the application

```powershell
uvicorn app.main:app --reload
```

Open:
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

Stop the server with Ctrl+C.

## Demo accounts (local practice only)

| Role | Email | Password |
|---|---|---|
| Customer | customer@shopsphere.example.com | DemoPass123! |
| Admin | admin@shopsphere.example.com | AdminPass123! |

The app returns a simplified demo bearer token. Password handling and token
security are deliberately educational and are not suitable for production.

## Run automated tests

The tests use isolated temporary SQLite databases:

```powershell
pytest
```

Create an HTML report:

```powershell
New-Item -ItemType Directory -Force reports
pytest --html=reports/report.html --self-contained-html
Start-Process .\reports\report.html
```

## Import Postman collection

1. Start the application using the uvicorn command above.
2. Open Postman.
3. Select Import.
4. Choose `postman/ShopSphere.postman_collection.json`.
5. Run the customer login request first, then try catalogue, cart, and checkout.

The collection uses a local base URL and demo credentials only.

## Repository guide
- `app/` – application under test and SQLite persistence
- `tests/` – automated API tests
- `postman/` – importable API collection
- `docs/` – business workflows, test plan, test cases, strategy, learning roadmap
- `sql/` – relational schema learning reference
- `.github/workflows/` – basic CI test workflow

## Suggested GitHub repository description

`Industry-domain e-commerce QA project featuring a FastAPI demo store, Python/pytest API automation, manual test cases, Postman collection, and CI.`

## Known limitations
This is a training application, not production commerce software:
- Demo passwords are stored as plain text.
- Demo bearer tokens are not secure or expiring.
- Payment is simulated; no gateway or real card data is used.
- No shipping, tax, coupons, refunds, or email notifications.
- SQLite is used for easy local setup; MySQL is a planned extension.
- No browser UI is included yet; Playwright UI automation is a later learning stage.
- Advanced concurrency, security, and performance testing are not implemented.

## Before publishing to GitHub
1. Install dependencies and run the application.
2. Open `/docs` and explore the endpoints.
3. Run `pytest` and inspect any failures.
4. Import and try the Postman collection.
5. Read the test plan and manual cases.
6. Never add real passwords, API keys, personal data, or payment information.
7. Keep your README accurate about what you have personally run and understood.

## Progressive learning plan
Start with `docs/learning_roadmap.md`. The goal is to understand the project in
stages, add genuine test evidence, and extend it as you learn SQL, Requests,
Playwright, and CI.
