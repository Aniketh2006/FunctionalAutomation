# Functional & API Test Automation

An automated software testing framework developed using
Python, Playwright, Pytest and Requests.

This project was developed as part of my internship learning
to understand functional testing, API automation, integration
testing and continuous integration through practical implementation.

## Application Under Test

- Application: Practice Software Testing - Toolshop
- Frontend: https://practicesoftwaretesting.com/
- Backend: https://api.practicesoftwaretesting.com/
- API Documentation: https://api.practicesoftwaretesting.com/api/documentation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Automation programming |
| Playwright | Browser and functional UI automation |
| Pytest | Test execution and management |
| Requests | Direct REST API testing |
| Pytest HTML | Test report generation |
| Python-dotenv | Environment configuration |
| Git and GitHub | Version control |
| GitHub Actions | On-demand CI test execution |

## Test Results

Verified locally on December 9, 2026.

| Test Suite | Total | Passed | Skipped |
|---|---:|---:|---:|
| Quick Regression | 33 | 33 | 0 |
| Full Regression | 61 | 60 | 1 |
| Opt-in Purchase E2E | 1 | 1 | 0 |

- Total distinct test cases: 61
- Functional UI tests: 41
- Direct API tests: 20
- Quick regression execution: 115.84 seconds
- Full regression execution: 378.76 seconds
- Final regression failures: 0

All 61 distinct tests passed across the recorded executions.

The purchase E2E test was executed separately and intentionally
skipped during normal regression to avoid unnecessary order creation.

## Test Coverage

| Module | Test Cases |
|---|---:|
| Homepage | 4 |
| Login and form validation | 9 |
| Product listing, sorting, search and filtering | 10 |
| Quantity and cart functionality | 8 |
| Checkout and payment validation | 6 |
| Complete purchase E2E | 1 |
| API smoke testing | 3 |
| Product API testing | 5 |
| Authentication API testing | 3 |
| Cart API testing | 6 |
| Security validation | 4 |
| UI and API integration | 2 |
| **Total** | **61** |

## Functional Testing

The functional automation suite covers:

- Homepage navigation
- Valid and invalid login
- Required field validation
- Password masking
- Registration and password recovery navigation
- Product listing and details
- Product search, sorting and category filtering
- Adding and removing cart items
- Quantity updates and boundary validation
- Cart price and total calculation
- Checkout authentication
- Billing address validation
- Payment method selection
- Initial negative payment validation
- Simulated order placement
- Invoice confirmation and history
- Cart clearance after order creation
- Logout and protected page access

## API Testing

The API automation suite covers:

- HTTP status code validation
- Authentication and access token generation
- Authenticated customer profile
- Invalid credentials and authorization headers
- Product listing and search
- Product detail consistency
- Dynamic resource ID extraction
- Cart creation, retrieval, update and deletion
- Complete cart API lifecycle
- Automatic temporary API cart cleanup
- Authentication session isolation

## End-to-End Workflow

```mermaid
flowchart TD
    A[Open Toolshop] --> B[Select Product]
    B --> C[Add to Cart]
    C --> D[Validate Cart Total]
    D --> E[Authenticate Customer]
    E --> F[Enter Billing Address]
    F --> G[Select Cash on Delivery]
    G --> H[Validate Simulated Payment]
    H --> I[Confirm Order]
    I --> J[Extract Invoice Number]
    J --> K[Verify Cart Clearance]
    K --> L[Verify Invoice History and Total]
```

The simulated purchase workflow was successfully verified
using a dedicated demo customer account.

## Framework Architecture

```mermaid
flowchart TD
    A[Pytest Test Runner] --> B[Fixtures]
    B --> C[Page Object Model]
    B --> D[API Client]
    C --> E[Playwright]
    D --> F[Python Requests]
    E --> G[Frontend]
    F --> H[Backend API]
    G --> H
    A --> I[HTML Reports]
```

## Project Structure

```text
FunctionalAutomation/
├── .github/
│   └── workflows/
│       └── automation.yml
├── api/
│   └── api_client.py
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── product_details_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── api/
│   │   ├── test_auth.py
│   │   ├── test_cart.py
│   │   ├── test_products.py
│   │   ├── test_security.py
│   │   └── test_smoke_api.py
│   └── ui/
│       ├── test_homepage.py
│       ├── test_login.py
│       ├── test_products.py
│       ├── test_cart.py
│       ├── test_checkout.py
│       ├── test_order_e2e.py
│       ├── test_security.py
│       └── test_integration.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository and enter the project directory

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

### 4. Configure the environment

```bash
cp .env.example .env
```

Update `.env` with valid dedicated demo account credentials.

```dotenv
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
TEST_EMAIL=your_test_email
TEST_PASSWORD=your_test_password
```

Do not commit the actual `.env` file.

## Running Tests

### Collect all tests

```bash
python -m pytest --collect-only -q
```

### Quick regression

```bash
ALLOW_TEST_ORDER=0 python -m pytest -m quick -v
```

### Full regression

```bash
ALLOW_TEST_ORDER=0 python -m pytest -m full -v
```

### UI tests

```bash
ALLOW_TEST_ORDER=0 python -m pytest -m ui -v
```

### API tests

```bash
python -m pytest -m api -v
```

### Visible browser execution

```bash
ALLOW_TEST_ORDER=0 python -m pytest -m ui -v --headed
```

### Generate HTML report

```bash
mkdir -p reports

ALLOW_TEST_ORDER=0 python -m pytest -m full -v \
    --html=reports/full_regression_report.html \
    --self-contained-html
```

### Simulated purchase E2E

Only execute using an authorized dedicated demo account.

```bash
ALLOW_TEST_ORDER=1 python -m pytest \
    tests/ui/test_order_e2e.py -v --headed
```

This test creates a simulated order and is disabled by default.

## Pytest Markers

| Marker | Purpose |
|---|---|
| quick | Essential regression tests |
| full | Complete regression suite |
| ui | Browser-based functional tests |
| api | Direct backend tests |
| e2e | Connected workflow and integration tests |

## Automation Practices

- Descriptive test function names
- Page Object Model
- Reusable Pytest fixtures
- Fixture dependencies
- Parameterized test cases
- Dynamic resource IDs
- In-memory access token management
- Environment-based credential configuration
- Condition-based browser waits
- Independent business logic assertions
- Temporary API cart cleanup
- Explicit opt-in for order creation

## GitHub Actions

The repository includes a manually triggered workflow
for quick and full API regression execution.

The CI workflow automatically registers a fresh dedicated
demo account. GitHub repository secrets are not required
when automatic account mode is enabled.

Credentials and access tokens are retained in memory.

Order creation is disabled in the CI workflow.

The workflow configuration is included in the repository.
Remote execution must be verified separately.

## Challenges and Observations

During development, I encountered browser navigation timeouts,
duplicate locators, asynchronous UI updates, changing category
IDs and authentication failures.

These were investigated using browser network responses,
API status codes and targeted test executions.

The category test was improved to retrieve its ID dynamically
instead of depending on a fixed database value.

An intermittent HTTP 422 invoice creation failure was also
observed. A subsequent execution passed, but its original
root cause was not confirmed.

The public demo environment may change or reset its test data.
Valid test credentials should be verified before execution.

## Limitations

- Testing was performed against a public demo environment.
- Actual electronic payment processing was not tested.
- Payment-provider rejection was not verified.
- Empty credit card testing covered initial form validation.
- Security coverage is limited to basic authentication,
  authorization and session checks.
- Raw reports and screenshots are excluded from Git because
  failure diagnostics may contain sensitive information.
- GitHub Actions execution requires separate verification.

## Learning Outcomes

Through this project, I gained practical experience in
functional automation, API testing, Pytest fixtures,
Page Object Model, API chaining, CRUD operations,
integration testing, regression testing, debugging,
test reporting and CI workflow configuration.

## Author

Shetty Aniketh Nishikanth

Computer Science and Engineering
Manipal Institute of Technology

Internship Learning Project


## Dynamic Test Account Provisioning

The public demo environment may periodically reset its data.
To avoid depending on previously registered accounts, the
framework supports automatic test account registration.

### Automatic mode

```bash
TEST_ACCOUNT_MODE=auto ALLOW_TEST_ORDER=0 python -m pytest -m quick -v
```

### Manual mode

```bash
TEST_ACCOUNT_MODE=manual ALLOW_TEST_ORDER=0 python -m pytest -m quick -v
```

Automatic mode generates unique credentials and registers
one account per test session when authentication is required.

Local verification of automatic account provisioning:

- Registration API: PASS
- Authentication API: PASS
- Customer profile: PASS
- API and UI authentication tests: 4 passed

Automatic registration reduces dependency on persistent test
accounts. Database resets during execution may still cause
test failures.

Generated accounts may remain until the demo environment resets.


## Cloud CI Execution Scope

GitHub-hosted browser requests to the Toolshop frontend
returned HTTP 403 with a Cloudflare challenge.

Therefore, GitHub Actions executes direct API tests,
while the complete functional UI suite remains available
for local Playwright execution.

Cloud quick API suite: 10 tests.
Cloud full API suite: 20 tests.

The frontend access restriction is documented rather
than bypassed. All existing UI tests are retained.
