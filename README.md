# ShopSphere – E-commerce QA Automation Portfolio

A self-contained e-commerce API and QA automation portfolio project built using Python and FastAPI. It simulates common online-shopping workflows and demonstrates manual test design, API testing, and automated testing with pytest.

> **Portfolio note:** This is a self-built learning project using a simulated application. It is not professional work experience, a real merchant, or a production-ready commerce system. All project features and test results should be understood and verified before being presented as personal work.

## Business Workflows

- Customer registration and login
- Product catalogue and product search
- Category and price filtering
- Product sorting
- Shopping cart operations (add, update, remove)
- Cart total calculation
- Checkout with simulated payment methods
- Order history and order details
- Admin product creation
- Inventory and stock management
- Role-based access validation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend REST API |
| SQLite | Local database |
| pytest | Automated testing framework |
| FastAPI TestClient | API endpoint testing |
| Postman | Manual API testing |
| Git and GitHub | Version control and project hosting |
| GitHub Actions | Continuous integration |

## Project Structure

```text
ShopSphere-QA/
│
├── app/
│   ├── main.py
│   └── database.py
│
├── tests/
│   ├── conftest.py
│   ├── test_admin.py
│   ├── test_cart_checkout_orders.py
│   ├── test_health_auth.py
│   └── test_products.py
│
├── postman/
│   └── ShopSphere.postman_collection.json
│
├── docs/
│   ├── business_workflows.md
│   ├── test_plan.md
│   ├── manual_test_cases.md
│   ├── bug_report_template.md
│   ├── test_strategy.md
│   └── learning_roadmap.md
│
├── sql/
│
├── .github/
│   └── workflows/
│
├── reports/
│
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- pip
- Git
- Postman (for manual API testing)

## Installation and Setup (Windows PowerShell)

Clone the repository:

```powershell
git clone https://github.com/Harendrajeetsingh24/shopsphere-qa-portfolio-26.git
```

Navigate into the project:

```powershell
cd shopsphere-qa-portfolio-26
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the Application

Start the FastAPI application:

```powershell
uvicorn app.main:app --reload
```

Open these endpoints in your browser:

- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

Stop the server using `Ctrl + C`.

## Demo Accounts

For local practice only:

| Role | Email | Password |
|---|---|---|
| Customer | customer@shopsphere.example.com | DemoPass123! |
| Admin | admin@shopsphere.example.com | AdminPass123! |

The application uses simplified demo authentication. Password handling and bearer-token security are educational and are not suitable for production.

## Automated API Testing

The project includes pytest test cases covering:

- Authentication and registration
- Product catalogue and search
- Product filtering and sorting
- Cart operations
- Cart quantity and stock validation
- Checkout and order creation
- Customer order access
- Admin permissions
- Inventory management

Run the complete test suite:

```powershell
python -m pytest -v
```

## Verified Test Results

Latest verified local execution:

| Result | Count |
|---|---:|
| Passed | 31 |
| Failed | 0 |
| Skipped | 0 |
| Errors | 0 |
| Warnings | 3 |

**Execution time:** 1.57 seconds

**Environment:**
- Python 3.12.10
- pytest 8.3.5
- pytest-html 4.1.1
- Windows 11

All 31 automated tests passed successfully.

The three warnings are deprecation warnings related to the current FastAPI/Starlette test setup. They are not test failures.

### Generate an HTML Test Report

Install dependencies from `requirements.txt`, then run:

```powershell
New-Item -ItemType Directory -Force reports
python -m pytest --html=reports/report.html --self-contained-html
```

Open the generated report:

```powershell
Start-Process .\reports\report.html
```

The HTML report is generated locally and is not required to be committed to GitHub.

## Manual API Testing with Postman

1. Start the application.
2. Open Postman.
3. Select Import.
4. Import `postman/ShopSphere.postman_collection.json`.
5. Run the customer login request first.
6. Test product catalogue, cart, and checkout endpoints.

The collection uses a local base URL and demo credentials only.

## Known Limitations

This project is designed for learning and portfolio demonstration, not production use.

- Demo passwords are stored as plain text.
- Demo bearer tokens are not secure or expiring.
- Payments are simulated; no real payment gateway is integrated.
- No shipping, tax, coupons, refunds, or email notifications.
- SQLite is used for local setup; MySQL is a planned extension.
- No browser-based frontend is included.
- Playwright browser automation is a future learning stage.
- Advanced performance, concurrency, and security testing are not implemented.

## Future Improvements

- Add Playwright browser automation.
- Extend API tests using Python Requests.
- Add MySQL database integration.
- Improve authentication and security.
- Add negative and edge-case scenarios.
- Expand CI testing with GitHub Actions.
- Add additional test reports and execution evidence.

## Learning Roadmap

Start with `docs/learning_roadmap.md` and progress through the project in stages.

The objective is to understand the application, learn API testing, strengthen Python and pytest skills, and gradually extend automation capabilities.

## Author

**Harendrajeet Singh**

GitHub: https://github.com/Harendrajeetsingh24

Repository: https://github.com/Harendrajeetsingh24/shopsphere-qa-portfolio-26

---

*This project is an independent QA learning and portfolio project.*