from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open your file (VERY IMPORTANT — use correct path)
driver.get("file:///C:/Users/madhu/OneDrive/Desktop/student-reg/index.html")

print("Page opened successfully")

# WAIT until element is present
wait = WebDriverWait(driver, 10)

name = wait.until(EC.presence_of_element_located((By.ID, "name")))
name.send_keys("Madhura")

driver.find_element(By.ID, "email").send_keys("test@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("9876543210")
driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()

driver.find_element(By.ID, "feedback").send_keys(
    "This is a very good feedback form and I really like using it"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()

import time
time.sleep(15)
driver.quit()