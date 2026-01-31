from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# https://sites.google.com/chromium.org/driver/

driver = webdriver.Chrome()

driver.get("website")

time.sleep(5)

WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.ID, "search for id window to login"))
)

input_element = driver.find_element(By.ID, "search for id window to login")
input_element.clear()
input_element.send_keys("login" + Keys.ENTER)
time.sleep(5)

WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.ID, "search password window to login"))
)

pwd = driver.find_element(By.ID, "search password window to login")
pwd.click()
pwd.send_keys("password")

pwd.send_keys(Keys.ENTER)

time.sleep(5)

try:
    restart = driver.find_element(By.XPATH, "//input[@value='restart if other user is logged in']")
    restart.click()
except NoSuchElementException:
    pass

time.sleep(5)

load_search = driver.find_element(By.ID, "button to start searching companies")
load_search.click()

time.sleep(5)

search_btn = driver.find_element(By.XPATH, "//span[@title='search companies']")
search_btn.click()

wait = WebDriverWait(driver, 360)

wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//div[@class='view results of the search']/a")
    )
)

TOTAL_COMPANIES = int(
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//td[@class='get total number of all companies']"))).text.replace(",", ""))

results = driver.find_element(By.XPATH, "//div[@class='button to view results']/a")
results.click()

time.sleep(10)


#here would lie an export logic, but it cannot be shared due to NDA

 
driver.quit()




