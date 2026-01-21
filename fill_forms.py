from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
web = webdriver.Chrome(options=options)
web.get("https://www.theautomationchallenge.com/crm")
web.set_window_size(800, 800)
wait = WebDriverWait(web, 10)



wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/div[5]/div/div/div[3]/div[7]/div/button"))).click()
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[2]/div/input'))).send_keys("crisanandreidamian@gmail.com")
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[3]/div/input'))).send_keys("Narutomes22s22@")
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[5]/div/button' ))).click()

time.sleep(2)
wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[1]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[1]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[2]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys("test@gmail.com")
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[2]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys("test@gmail.com")

state = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[3]/div[2]/select')))
state.click
state.send_keys("Utah")



web.find_element(By.XPATH,"//label[contains(text(), 'Male')]").click()
#web.find_element(By.XPATH, "//label[contains(text(), 'Female')]").click()

web.find_element(By.XPATH,"/html/body/div[1]/div[2]/div/div/div[2]/div[1]/button").click()