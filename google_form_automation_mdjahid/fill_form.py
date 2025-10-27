# fill_form.py
# Selenium script to auto-fill the Google Form and save a screenshot confirmation.png
# IMPORTANT:
# 1) Install Chrome and ChromeDriver (matching versions).
# 2) Put chromedriver executable in PATH or in the project folder.
# 3) Update the XPATHs/selectors in this script if the form structure differs.

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import os

def fill_google_form():
    # Use Chrome options to run headless if you prefer
    chrome_options = Options()
    # Uncomment the next line to run headless (no browser window)
    # chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # If chromedriver is in project folder, use: webdriver.Chrome('./chromedriver', options=chrome_options)
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://forms.gle/WT68aV5UnPajeoSc8")
    time.sleep(3)  # wait for form to load

    # === ADJUST THESE SELECTORS TO MATCH THE ACTUAL FORM ===
    # The selectors below are general examples. Google Forms DOM can be complex,
    # so inspect the form and update selectors accordingly.
    try:
        # Example: fill the first single-line text input (Name)
        text_inputs = driver.find_elements(By.XPATH, '//input[@type="text"]')
        if len(text_inputs) > 0:
            text_inputs[0].send_keys("Md Jahid")

        # Example: fill the first email input if present
        email_inputs = driver.find_elements(By.XPATH, '//input[@type="email"]')
        if len(email_inputs) > 0:
            email_inputs[0].send_keys("mdjahid84206729@gmail.com")

        # Example: fill the first textarea (paragraph answer)
        textareas = driver.find_elements(By.TAG_NAME, 'textarea')
        if len(textareas) > 0:
            textareas[0].send_keys("This response was submitted by an automated Selenium script for assignment. Verification code: GNFPYC")

        time.sleep(1)

        # Click submit button - Google Forms uses a button with role="button" and text 'Submit' in many locales
        submit_buttons = driver.find_elements(By.XPATH, "//span[contains(., 'Submit') or contains(., 'submit')]/ancestor::button")
        if submit_buttons:
            submit_buttons[0].click()
        else:
            # fallback: click the button element
            btns = driver.find_elements(By.XPATH, "//button[@type='button']")
            if btns:
                btns[-1].click()

        time.sleep(3)  # wait for confirmation page

        # Save screenshot
        out_path = os.path.join(os.getcwd(), "confirmation.png")
        driver.save_screenshot(out_path)
        print("Saved screenshot to", out_path)
    except Exception as e:
        print("Error during form fill:", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    fill_google_form()
