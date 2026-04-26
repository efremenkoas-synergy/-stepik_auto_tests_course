from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "https://online.taxcom.ru"
browser = webdriver.Chrome()
browser.get(link)

authlog = browser.find_element(By.ID, "loginPassTab")
authlog.click()
time.sleep(5)

inputlogin = browser.find_element(By.ID, "login")
inputlogin.send_keys("237201e@host21.taxcom.ru")
time.sleep(5)

inputpass = browser.find_element(By.ID, "password")
inputpass.send_keys("3195C3B8B7")
time.sleep(5)

entry = browser.find_element(By.CSS_SELECTOR, "[class='ButtonStyled-grh9yt-0 lbMHEL']")
entry.click()
time.sleep(5)

settings = browser.find_element(By.CSS_SELECTOR, "[class='Wrappers__MenuItem-cqcyo5-8 kbkNLl']")
settings.click()

time.sleep(10)