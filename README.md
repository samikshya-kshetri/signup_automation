# Signup Automation

Script to automate the signup flow on https://authorized-partner.vercel.app/ using Python and Playwright.

## Demo Video
Link: https://drive.google.com/file/d/1CB0K0Jfb36o7Dvj4F476GmP_wwNSWPEO/view?usp=sharing

## Setup & Environment
- OS: Ubuntu Linux
- Python: 3.14.4
- Playwright: 1.65.2
- Browser: Chromium

## How to Run
1. Clone the repo and open the folder:
   git clone <your-repo-url>
   cd partner-signup-automation

2. Create and activate virtual environment:
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies and browser:
   pip install -r requirements.txt
   playwright install chromium

4. Make sure `sample_doc.pdf` is in the same folder, then run:
   python3 signup_automation_script.py

## Notes & Test Data
- Used test values for agency details, Nepal as country, experience/metrics numbers, preferred countries, and `sample_doc.pdf` for the file upload.
- Change the email and phone number in `signup_automation_script.py` before running again so it doesn't hit duplicate account errors.
- Pauses at the OTP step to enter the code sent to email, then completes the rest of the steps up to `/admin/profile`.
