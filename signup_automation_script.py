import random
import time
import os
from otp_reader import get_otp
import re
import base64
from playwright.sync_api import sync_playwright, expect
from dotenv import load_dotenv
load_dotenv()

MY_GMAIL = "shahisobiya31"  

email = f"{MY_GMAIL}+{int(time.time())}@gmail.com"
prefix = random.choice(["984", "985", "986", "980", "981", "982"])
phone = prefix + str(random.randint(1000000, 9999999))
password = "Test@12345"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    
    page.goto("https://authorized-partner.vercel.app/register")
    page.get_by_role("checkbox").check()
    page.get_by_role("button", name="Continue").click()

   
    page.get_by_placeholder("Enter Your First Name").fill("Test")
    page.get_by_placeholder("Enter Your Last Name").fill("User")
    page.get_by_placeholder("Enter Your Email Address").fill(email)
    page.get_by_placeholder("00-00000000").fill(phone)

    passwords = page.locator("input[type='password']")
    expect(passwords).to_have_count(2)
    passwords.nth(0).fill(password)
    passwords.nth(1).fill(password)

    print("Email used:", email)
    page.get_by_role("button", name="Next").click()

    code = get_otp(f"{MY_GMAIL}@gmail.com", os.environ["GMAIL_APP_PASSWORD"], email)
    print("OTP:", code)

    page.get_by_role("textbox").first.click()
    page.keyboard.type(code, delay=100)
    page.get_by_role("button", name=re.compile("verify", re.I)).click()

    
    stamp = int(time.time())

    page.get_by_placeholder("Enter Agency Name").fill(f"Test Agency {stamp}")
    page.get_by_placeholder("Enter Your Role in Agency").fill("Manager")
    page.get_by_placeholder("Enter Your Agency Email Address").fill(
        f"{MY_GMAIL}+agency{stamp}@gmail.com"
    )
    page.get_by_placeholder("Enter Your Agency Website").fill(f"testagency{stamp}.com")
    page.get_by_placeholder("Enter Your Agency Address").fill("Kathmandu, Nepal")
    
    page.get_by_text("Select Your Region of Operation").click()
    page.get_by_placeholder("Search...").fill("Nepal")
    page.get_by_text("Nepal", exact=True).click()
    page.keyboard.press("Escape")   

    page.get_by_role("button", name="Next").click()

     
    page.get_by_text("Select Your Experience Level").click()
    page.get_by_role("option", name="3 years", exact=True).click()

    page.get_by_placeholder("Enter an approximate number.").fill("50")
    page.get_by_placeholder("E.g., Undergraduate admissions to Canada.").fill(
        "Undergraduate admissions to Canada"
    )
    page.get_by_placeholder("E.g., 90%").fill("90")

    page.get_by_text("Career Counseling").click()
    page.get_by_text("Admission Applications").click()

    page.get_by_role("button", name="Next").click()

      
    page.get_by_placeholder("Enter your registration number").fill(f"REG{stamp}")

    page.get_by_text("Select Your Preferred Countries").click()
    page.get_by_placeholder("Search...").fill("Australia")
    page.get_by_text("Australia", exact=True).click()
    page.keyboard.press("Escape")

    page.get_by_text("Universities", exact=True).click()
    page.get_by_text("Colleges", exact=True).click()

    page.get_by_placeholder("E.g., ICEF Certified Education Agent").fill(
        "ICEF Certified Education Agent"
    )

    
    png = base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
    )
    os.makedirs("test_data", exist_ok=True)
    for name in ["registration.png", "certificate.png"]:
        with open(f"test_data/{name}", "wb") as f:
            f.write(png)

    uploads = page.locator("input[type='file']")
    uploads.nth(0).set_input_files("test_data/registration.png")
    uploads.nth(1).set_input_files("test_data/certificate.png")
    page.wait_for_timeout(3000)   # give the uploads time to finish

    page.get_by_role("button", name="Submit").click()

    
    expect(page.get_by_text("My Profile")).to_be_visible(timeout=30000)
    print("SIGNUP SUCCESSFUL")
    
    browser.close()