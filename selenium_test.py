from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

# Initialize the Chrome driver

driver = webdriver.Chrome()

# Open the KC Das Sweets website
driver.get("https://kcdasonline.com/")
driver.maximize_window()
# Wait for the page to load
time.sleep(5)

#scroll page
for i in range(0,10):
    driver.find_element(by=By.TAG_NAME,value="body").send_keys(Keys.PAGE_DOWN)
    time.sleep(2)
for i in range(0,10):
    driver.find_element(by=By.TAG_NAME,value="body").send_keys(Keys.PAGE_UP)
    time.sleep(2)

#account
account=driver.find_element('xpath','//*[@id="customer_login_link"]')
account.click()
time.sleep(3)

#username and password
username=driver.find_element('xpath','//*[@id="CustomerEmail"]')
username.send_keys('enter username')
time.sleep(3)
password=driver.find_element('xpath','//*[@id="CustomerPassword"]')
password.send_keys('enter password')
time.sleep(3)

#signin
signin=driver.find_element('xpath','//*[@id="customer_login"]/p[1]/input')
signin.click()
time.sleep(3)

#scroll page
for i in range(0,1):
    driver.find_element(by=By.TAG_NAME,value="body").send_keys(Keys.PAGE_DOWN)
    time.sleep(2)
for i in range(0,2):
    driver.find_element(by=By.TAG_NAME,value="body").send_keys(Keys.PAGE_UP)
    time.sleep(2)

#ndsweets
ndsweets=driver.find_element('xpath','//*[@id="SiteNav"]/li[2]/a')
ndsweets.click()
time.sleep(3)

#scrolldown
driver.execute_script("window.scrollTo(0,200)")
time.sleep(3)

#productclick
p1=driver.find_element('xpath','//*[@id="MainContent"]/div/div/div[2]/a')
p1.click()
time.sleep(3)

#srolldown
driver.execute_script("window.scroll(0,100)")
time.sleep(2)

#quantityplus
quantityplus=driver.find_element('xpath','//*[@id="AddToCartForm-product-template"]/div[1]/div/button[2]')
quantityplus.click()
time.sleep(3)

#add to cart
atc=driver.find_element('xpath','//*[@id="AddToCart-product-template"]')
atc.click()
time.sleep(3)

#scrollup
driver.execute_script("window.scrollTo(0,-100)")
time.sleep(3)

#viewcart
viewcart=driver.find_element('xpath','//*[@id="SiteNavSearchCart"]/a')
viewcart.click()
time.sleep(3)

#quantityminus
quantityminus=driver.find_element('xpath','//*[@id="CartProducts"]/tr/td[3]/div/button[1]')
quantityminus.click()
time.sleep(3)

#kdsweets
kdsweets=driver.find_element('xpath','//*[@id="SiteNavLabel-kolkata-delivered-sweets"]')
kdsweets.click()
time.sleep(3)

#snacks
snacks=driver.find_element('xpath','//*[@id="SiteNavLinklist-kolkata-delivered-sweets"]/ul/div/div[1]/li[5]/a')
snacks.click()
time.sleep(3)

#filter
filter=driver.find_element('xpath','//*[@id="SortBy"]')
filter.click()
time.sleep(3)

#sortbynew
sortbynew=driver.find_element('xpath','//*[@id="SortBy"]/option[8]')
sortbynew.click()
time.sleep(3)

#scrolldown
driver.execute_script("window.scrollTo(0,900)")
time.sleep(3)

#snackselect
snackselect=driver.find_element('xpath','//*[@id="MainContent"]/div/div/div[12]/a')
snackselect.click()
time.sleep(3)

#addtc
addtc=driver.find_element('xpath','//*[@id="AddToCart-product-template"]')
addtc.click()
time.sleep(3)

#search
search=driver.find_element('xpath','//*[@id="SiteNavSearchCart"]/form')
search.click()
time.sleep(2)
sn=driver.find_element('xpath','//*[@id="SiteNavSearch"]')
sn.send_keys('lassi')
time.sleep(2)
se=driver.find_element('xpath','//*[@id="SiteNavSearchCart"]/form/button')
se.click()
time.sleep(3)

#scrolldown
driver.execute_script("window.scrollTo(0,300)")
time.sleep(3)

#p1select
p1=driver.find_element('xpath','//*[@id="MainContent"]/div/div/div[1]/a')
p1.click()
time.sleep(3)

#scrolldown
driver.execute_script("window.scrollTo(0,300)")
time.sleep(3)

#adtoc
adtoc=driver.find_element('xpath','//*[@id="AddToCartText-product-template"]')
adtoc.click()
time.sleep(2)

#viewcart
viewcart=driver.find_element('xpath','//*[@id="SiteNavSearchCart"]/a')
viewcart.click()
time.sleep(3)

#scrolldown
driver.execute_script("window.scrollTo(0,200)")
time.sleep(3)

#remove
rem=driver.find_element('xpath','//*[@id="CartProducts"]/tr/td[2]/p/a')
rem.click()
time.sleep(2)

#logout
lout=driver.find_element('xpath','//*[@id="customer_logout_link"]')
lout.click()
time.sleep(2)

# Close the browser
driver.quit()