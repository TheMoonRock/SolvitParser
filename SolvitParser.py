from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

def solvit_parser(link):
    driver = webdriver.Firefox()
    driver.get(link)
    elem = driver.find_element(By.CLASS_NAME, "flex gap-1 items-center text-slate-500 dark:text-slate-400 hover:underline hover:decoration-1 hover:decoration-slate-300 hover:underline-offset-4")
    elem.click()
    time.sleep(15)
    driver.close()

if __name__ == "__main__":
    one_test_url = "https://solvit.space/questions/3182?topic_id=21"
    print(solvit_parser(one_test_url))
