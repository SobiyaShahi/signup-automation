Automates the full signup at https://authorized-partner.vercel.app/
with no manual input, including email OTP verification.

# Environments
- OS: Windows 11
- Language: Python 3.15.2
- Framework: Playwright 1.66.1
- Browser: Chromium 161.0.8219.4

# Prerequisites
- Python and internet access
- Gmail account with 2-Step Verification and an app password

# Setup
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```
1. Copy `.env.example` to `.env` and add your Gmail app password.
2. In `signup_automation_script.py`, set `MY_GMAIL` to your actual Gmail name to receive the OTP.

# How to run
```
python signup_automation_script.py
```
On success it prints `SIGNUP SUCCESSFUL` and saves `success.png`.

# Flow covered
1. Accept terms
2. Account setup
3. Email OTP (read automatically)
4. Agency details
5. Professional experience
6. Verification, document upload and submit

# Test data
- Email: Gmail alias with a timestamp, new on each run
- Phone: random number with prefixes
- Password: Test@12345 (dummy account only)
- Name: Test User
- Documents: two dummy PNG files created by the script

# Files
- `signup_automation_script.py`: main flow
- `otp_reader.py`: reads the OTP from Gmail