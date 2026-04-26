from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import math
import os


link = "http://suninjuly.github.io/file_input.html"
browser = webdriver.Chrome()
browser.get(link)

input1 = browser.find_element(By.NAME, "firstname")
input1.send_keys("Andrey")
input2 = browser.find_element(By.NAME, "lastname")
input2.send_keys("E")
input3 = browser.find_element(By.NAME, "email")
input3.send_keys("mail@mail.ru")

current_dir = os.path.abspath(os.path.dirname(__file__))
file_name = "test.txt"
file_path = os.path.join(current_dir, file_name)
el = browser.find_element(By.CSS_SELECTOR, "#file")
el.send_keys(file_path)
button = browser.find_element(By.CSS_SELECTOR, "[class*='btn btn-primary']")
button.click()
time.sleep(5)
