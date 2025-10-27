# Google Form Automation Assignment - Md Jahid

This project contains scripts to:
1. Auto-fill the Google Form using Selenium and save a screenshot of the confirmation page.
2. Send the assignment email (with attachments) using a Flask endpoint.

## Files
- `fill_form.py`     : Selenium script. Produces `confirmation.png`.
- `send_email.py`    : Flask app to send email to tech@themedius.ai (CC hr@themedius.ai).
- `requirements.txt` : Python dependencies.
- `resume.pdf`       : Placeholder resume (replace with your real resume).
- `confirmation.png` : (Generated after running `fill_form.py`).

## Setup (local)
1. Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate    # macOS/Linux
   venv\Scripts\activate     # Windows
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Download ChromeDriver matching your Chrome version and place it in PATH or project root.

4. Run Selenium script to fill the form:
   ```
   python fill_form.py
   ```
   This will create `confirmation.png` in the project root.

5. Set environment variables for sending email (use Gmail App Password):
   ```
   export SENDER_EMAIL='mdjahid84206729@gmail.com'
   export SENDER_PASSWORD='your_app_password'
   ```
   On Windows (CMD):
   ```
   set SENDER_EMAIL=mdjahid84206729@gmail.com
   set SENDER_PASSWORD=your_app_password
   ```

6. Place your real `resume.pdf` in the project root (replace the placeholder).

7. Run Flask app and send email:
   ```
   python send_email.py
   # In browser open: http://127.0.0.1:5000/send-assignment
   ```

## Verification Code
GNFPYC

## Notes / Tips
- Do NOT commit real email passwords to GitHub. Use environment variables or GitHub Secrets.
- If Google Form layout is complex, inspect the form and update XPATH selectors in `fill_form.py`.
- If headless Chrome fails to submit, run without headless flag to debug.

Good luck! — Md Jahid
