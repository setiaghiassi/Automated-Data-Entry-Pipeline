import requests
import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium import webdriver

class House:
    def __init__(self):
        self.ZILLOW_CLONE = "https://appbrewery.github.io/Zillow-Clone/"
        self.DOC = "https://docs.google.com/forms/d/e/1FAIpQLSd_6YdLqKOj4Tt1REWrGkCmWCvXXek4V47NcW9Na7tLSGdAEg/viewform?usp=sharing&ouid=116863674448735861258"

        self.all_links = []
        self.all_prices = []
        self.all_address = []

        response=requests.get(url = self.ZILLOW_CLONE)
        self.soup=BeautifulSoup(response.text,"html.parser")

        chrome_options=webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach",True)
        self.driver=webdriver.Chrome(options=chrome_options)
    def information(self):
        listing = self.soup.select(selector=".ListItem-c11n-8-84-3-StyledListCardWrapper")
        for item in listing :
            link_tag = item.find("a")
            self.all_links.append(link_tag.get("href"))

            price_tag = item.find(class_="PropertyCardWrapper__StyledPriceLine")
            price_text = price_tag.text.split("+")[0].split("/")[0]
            self.all_prices.append(price_text)

            addr_tag = item.find("address")
            self.all_address.append(addr_tag.text.replace(" | ", " ").strip())

    def fill(self):
        self.driver.get(url = self.DOC)
        wait_time = 10

        for num in range(len(self.all_links)):
            time.sleep(wait_time)
            
            address_field = self.driver.find_element(By.CSS_SELECTOR,value=".whsOnd.zHQkBf")
            address_field.send_keys(self.all_address[num])

            price_field = self.driver.find_element(By.XPATH,value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
            price_field.send_keys(self.all_prices[num])

            link_field = self.driver.find_element(By.XPATH,value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
            link_field.send_keys(self.all_links[num])

            submit_button = self.driver.find_element(By.XPATH,value='//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div')
            submit_button.click()

            time.sleep(2)

            another_response = self.driver.find_element(By.XPATH,value="//a[contains(@href, 'form_confirm')]")
            another_response.click()

bot = House()
bot.information()
bot.fill()