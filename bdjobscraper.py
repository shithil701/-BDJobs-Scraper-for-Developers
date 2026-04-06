import pyautogui
import subprocess
from pathlib import Path
import os, re, time, random, json
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

import requests
from bs4 import BeautifulSoup
import urllib.parse
from datetime import datetime, timedelta
options = uc.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
#options.add_argument("--headless=new")
options.add_argument("--disable-blink-features=AutomationControlled")

options.add_argument('--disable-popup-blocking') 

options.add_argument("--disable-infobars")
options.add_argument("--disable-notifications")
# options.add_argument("--start-maximized")
options.add_argument("--no-first-run")
options.add_argument("--no-default-browser-check")
# Disable WebRTC IP leak
options.add_argument("--disable-webrtc")
options.add_argument("--force-webrtc-ip-handling-policy=disable_non_proxied_udp")
options.add_argument("--webrtc-ip-handling-policy=disable_non_proxied_udp")
options.add_argument("--enforce-webrtc-ip-permission-check")
options.add_argument("--disable-features=WebRtcHideLocalIpsWithMdns")


search_query = input("Search with job name: ")

driver = uc.Chrome(
    options=options,
    use_subprocess=True,
    version_main=144
)
driver.maximize_window()
time.sleep(0.1)

totalPagesNum = 0
jodsSerial = 0


encoded_keyword = urllib.parse.quote(search_query)
url = f"https://bdjobs.com/h/jobs?qOT=&txtsearch={encoded_keyword}&lang=en"

driver.get(url)

WebDriverWait(driver, 60).until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, "app-job-card")
    )
)

try:
    totalJobs = driver.find_element(By.CSS_SELECTOR, "span.text-lg.font-bold.text-\\[\\#B32D7D\\]").text.strip()
    print(totalJobs)
except:
    print("No Jobs")

try:
    totalVacancies = driver.find_element(By.CSS_SELECTOR, "span.text-sm.text-\\[\\#626262\\].font-bold").text.strip()
    print(totalVacancies)
except:
    print("No Vacancies")

try:
    last_page = max(
        int(b.text)
        for b in driver.find_elements(By.XPATH, "//nav[@aria-label='Pagination']//button")
        if b.text.strip().isdigit()
    )
    totalPagesNum = last_page
    print("Total Page:", last_page)
except:
    print("No Vacancies")

print(".......................................................................")
print("\n")         
time.sleep(0.1)

def scroll_page():
    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        new_height = driver.execute_script("return document.body.scrollHeight")
        
        if new_height == last_height:
            break

        last_height = new_height

def getjobinfo():
    global jodsSerial
    WebDriverWait(driver, 60).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "app-job-card")
        )
    )  
    cards = driver.find_elements(By.CSS_SELECTOR, "app-job-card")
#    print(".......................................................................")
#    print("\n")
#    print("Jobs List")
#    print(len(cards))
#    print("\n")
    
    for card in cards:
        try:
            print("Job No: ",jodsSerial)
            try:
                link = card.find_element(By.CSS_SELECTOR, "a[href]")
                href_value = link.get_attribute("href")
                print(href_value)
            except:
                print("No Link")
                
            try:
                title = card.find_element(By.CSS_SELECTOR, 'p[data-testid="job-title"]').text.strip()
                print(title)
            except:
                print("No Title")
                
            try:
                company = card.find_element(By.CSS_SELECTOR, "p.font-bold.text-\\[\\#333\\]").text.strip()
                print(company)
            except:
                print("No Company")
            try:   
                location = card.find_element(By.CSS_SELECTOR, "p.-mt-1.break-words.whitespace-normal.text-\\[\\#333\\]").text.strip()
                print(location)
            except:
                print("No Location")
            try:
                experience = card.find_element(By.CSS_SELECTOR, "span.exp-test").text.strip()
                print(experience)
            except:
                print("No Experience")
            try:
                deadline_block = card.find_element(By.CSS_SELECTOR, "div.my-2.md\\:flex")
                deadline = deadline_block.text.split("\n")[-1].strip()
                print(deadline)
            except:
                print("No Deadline")      
            print("\n\n")
            jodsSerial += 1
        except Exception as e:
            print(f"Scraping error: {e}")


getjobinfo()
for r in range(totalPagesNum - 1):
    pagesBtn = driver.find_elements(By.XPATH, "//button[@aria-label='Next']")
    pagesBtn[0].click()
    scroll_page()
    getjobinfo()

input("Press any key to exit! ")
driver.close()

        
