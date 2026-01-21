from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
web = webdriver.Chrome(options=options)
web.get("https://www.theautomationchallenge.com/crm")
web.set_window_size(800, 800)
wait = WebDriverWait(web, 10)
excel_data = pd.read_excel("challenge.xlsx", sheet_name="Sheet1")

wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/div[5]/div/div/div[3]/div[7]/div/button"))).click()
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[2]/div/input'))).send_keys("crisanandreidamian@gmail.com")
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[3]/div/input'))).send_keys("Narutomes22s22@")
wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[5]/div/div/div[1]/div[5]/div/button' ))).click()

time.sleep(2)

for index, row in excel_data.iterrows():
   first_name = row["first name"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[1]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys(first_name)
   last_name = row["last name"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[1]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys(last_name)
   gender = row["gender"]
   if gender == "Male":
        web.find_element(By.XPATH, "//label[contains(text(), 'Male')]").click()
   elif gender == "Female":
        web.find_element(By.XPATH, "//label[contains(text(), 'Female')]").click()
   address = row["address"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys(address)
   city = row["city"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys(city)
   state = row["state"]
   state_location = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[2]/div/div/div[1]/div[1]/div/div[2]/div/div/div[2]/div/div/div[3]/div[2]/select')))
   state_location.click
   state_location.send_keys(state)
   home_phone = row["home phone"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys(home_phone)
   work_phone = row["work phone"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys(work_phone)
   work_email = row["work email"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[2]/div/div/div[2]/div/div/div[2]/div[2]/input'))).send_keys(work_email)
   personal_email = row["personal email"]
   wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div/div/div[1]/div[2]/div/div[2]/div/div/div[2]/div/div/div[1]/div[2]/input'))).send_keys(personal_email)
   web.find_element(By.XPATH, "/html/body/div[1]/div[2]/div/div/div[2]/div[1]/button").click()












