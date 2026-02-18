import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(options=options)
driver.get('https://google.com')

search_bar = driver.find_element(By.NAME, 'q')
search_bar.send_keys('پایتون جادی مکتب خونه')
search_bar.submit()

# ⭐ صبر کن تا نتیجه‌ها لود شوند
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.TAG_NAME, "h3")))

# حالا HTML بگیر
soup = BeautifulSoup(driver.page_source, "html.parser")

name_list = soup.find_all('h3')

with open('name.txt','a',encoding='utf8') as f:
    for name in name_list:
        f.write(name.text)
        f.write('\n')
