from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

link = "https://suninjuly.github.io/registration2"

try:
    browser = webdriver.Chrome()
    browser.get(link)  
    input1 = browser.find_element(By.XPATH, '//input[@placeholder="Input your first name"]')
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.XPATH, '//input[@placeholder="Input your last name"]')
    input2.send_keys("Ivanov")
    input3 = browser.find_element(By.XPATH, '//input[@placeholder="Input your email"]')
    input3.send_keys("pochta@mail.ru")
    input4 = browser.find_element(By.XPATH, '//input[@placeholder="Input your phone:"]')
    input4.send_keys("+79876543210")
    input5 = browser.find_element(By.XPATH, '//input[@placeholder="Input your address:"]')
    input5.send_keys("Russia")
    button = browser.find_element(By.XPATH, '//button[@type="submit"]')
    button.click()

finally:
    # успеваем скопировать код за 5 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла
