import time
from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://authorized-partner.vercel.app/")
    page.get_by_role("link",name="Get started").click()

    page.locator("#remember").click()
    page.locator("button", has_text="Continue").click()

    page.locator('input[name="firstName"]').fill("Sami")
    page.locator('input[name="lastName"]').fill("Test")

    page.locator('input[name="email"]').fill("samikshyakshetri49@gmail.com")

    page.locator('input[name="phoneNumber"]').fill("9841234573")

    page.locator('input[name="password"]').fill("Test@1234")
    page.locator('input[name="confirmPassword"]').fill("Test@1234")
    page.locator("button", has_text="Next").click()

    #the otp is entered manually from thier respective recieved email
    verify_btn = page.locator("button", has_text="Verify Code")
    verify_btn.wait_for(state="visible", timeout=120000)
    page.wait_for_timeout(20000)  # gives you 20s to type the 6 digits in the browser
    verify_btn.click()

    page.locator('input[name="agency_name"]').fill("Test Agency")
    page.locator('input[name="role_in_agency"]').fill("QA Tester")
    page.get_by_placeholder("Enter Your Agency Email Address").fill("test.agency@example.com")
    page.get_by_placeholder("Enter Your Agency Website").fill("www.example.com")
    page.get_by_placeholder("Enter Your Agency Address").fill("Kathmandu, Nepal")
    region_dropdown = page.get_by_text("Select Your Region of Operation")
    region_dropdown.click()

    page.get_by_placeholder("Search...").fill("Nepal")
    page.get_by_text("Nepal", exact=True).click()

    page.locator("button", has_text="Next").click()

    page.get_by_text("Select Your Experience Level").click()
    page.locator("span", has_text="1 year").last.click()

    page.get_by_placeholder("Enter an approximate number.").fill("50")
    page.get_by_label("Focus Area").fill("Undergraduate & postgraduate admissions to Australia and Canada")
    page.get_by_label("Success Metrics").fill("85")

    page.get_by_label("Career Counseling").check()
    page.get_by_label("Admission Applications").check()

    page.locator("button", has_text="Next").click()

    page.get_by_placeholder("Enter your registration number").fill("REG-2026-001")
    page.get_by_text("Select Your Preferred Countries").click()
    page.get_by_text("Australia", exact=True).click()
    page.get_by_text("Canada", exact=True).click()
    page.keyboard.press("Escape")  #choose 2 only just for easiness
    page.get_by_label("Universities").check()
    page.get_by_label("Colleges").check()
    page.get_by_placeholder("E.g., ICEF Certified Education Agent").fill(
        "ICEF Certified Education Agent")
    page.locator('input[type="file"]').first.set_input_files("sample_doc.pdf")
    page.locator("button", has_text="Submit").click()

    page.wait_for_timeout(30000)
    browser.close()
