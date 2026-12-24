# Signup Automation

Automated signup flow tests.

## Structure

- `pages/` - page objects, with one class per signup step
- `utils/` - test data generation and email/OTP helpers
- `test_data/` - static test files
- `test_signup.py` - main signup flow test

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
pytest
```
