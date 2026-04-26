from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

link = "https://suninjuly.github.io/selects1.html"
browser = webdriver.Chrome()
browser.get(link)

num1_el = browser.find_element(By.ID, "num1")
num2_el = browser.find_element(By.ID, "num2")

num1 = int(num1_el.text)
num2 = int(num2_el.text)
sum = num1 + num2

select_el = browser.find_element(By.ID, "dropdown")
select = Select(select_el)
select.select_by_visible_text(str(sum))

button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
button.click()
time.sleep(5)