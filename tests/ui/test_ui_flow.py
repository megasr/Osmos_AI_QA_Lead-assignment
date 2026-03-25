import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://v0-lead-manager-app.vercel.app"
EMAIL = "admin@company.com"
PASSWORD = "Admin@123"

@pytest.fixture
def driver():
    driver = webdriver.Chrome(ChromeDriverManager().install())
    driver.maximize_window()
    yield driver
    driver.quit()

def test_ui_login_create_lead(driver):
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 10)

    # Login
    driver.find_element(By.ID, "email").send_keys(EMAIL)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "loginBtn").click()

    wait.until(EC.presence_of_element_located((By.ID, "dashboard")))
    assert "Dashboard" in driver.page_source

    # Create Lead
    driver.find_element(By.ID, "createLeadBtn").click()
    driver.find_element(By.ID, "name").send_keys("UI Test User")
    driver.find_element(By.ID, "email").send_keys("uitestuser@gmail.com")
    driver.find_element(By.ID, "priority").send_keys("Medium")
    driver.find_element(By.ID, "status").send_keys("New")
    driver.find_element(By.ID, "saveBtn").click()

    wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "lead-row")))
    leads = driver.find_elements(By.CLASS_NAME, "lead-row")
    assert any("UI Test User" in lead.text for lead in leads)
