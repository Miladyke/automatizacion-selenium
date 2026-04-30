from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

time.sleep(2)

busqueda = driver.find_element(By.NAME, "q")
busqueda.send_keys("Python automatizacion")
busqueda.send_keys(Keys.RETURN)

time.sleep(5)

driver.quit()