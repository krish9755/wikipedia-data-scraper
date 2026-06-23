from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

import pandas as pd
Title=[]
Paragraph=[]


driver= webdriver.Chrome()
driver.get("https://www.wikipedia.org/")

k=driver.find_element(By.NAME,"search")
k.send_keys("selenium")
k.send_keys(Keys.ENTER)


time.sleep(2)
c=driver.find_element(By.XPATH,"""//*[@id="mw-content-text"]/div[2]/p[2]/b[1]""")
Title.append(c.text)

n =driver.find_element(By.XPATH,"""//*[@id="mw-content-text"]/div[2]/p[2]""")

Paragraph.append(n.text)


df=pd.DataFrame({
    "TITLE":Title,
    "PARAGRAPH":Paragraph
})

df.to_csv("wikipedia.csv" ,index=False)
print(df)







driver.quit()