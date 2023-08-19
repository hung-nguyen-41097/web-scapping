import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

#May not need print into console 
#Cannot find the way to get data from tuple as it was in byte form

#url of the page we want to scrape
url = 'https://clutch.co/vn/web-developers'
  
# initiating the webdriver. Parameter includes the path of the webdriver.
driver = webdriver.Chrome() 
driver.get(url) 
  
# this is just to ensure that the page is loaded
time.sleep(5) 
  
html = driver.page_source
  
# this renders the JS code and stores all
# of the information in static HTML code.
  
# Now, we could simply apply bs4 to html variable
soup = BeautifulSoup(html, "html.parser")
companyList= soup.find_all('div', {'class' : 'rating-reviews sg-rating'})
# job_profiles = all_divs.find_all('a')
file = open("clutch-developers.txt", 'wb') 
array = []
line = '\n'

describeWhatCompanyDoes = "what your company does"
describePosition = "company and position"

for company in companyList:
    reviewHref = company.find('a').get('href')
    reviewLink = 'https://clutch.co' + reviewHref

    reviewDriver = webdriver.Chrome()
    reviewDriver.get(reviewLink)

    time.sleep(1) 

    reviewHtml = reviewDriver.page_source
    reviewSoup = BeautifulSoup(reviewHtml, "html.parser")
    reviewers = reviewSoup.find_all('article', {'class' : 'profile-review'})

    for reviewer in reviewers:
        # Loop through all the reviews of a company
        reviewArea = reviewer.find('div', {'class' : 'profile-review__text'})

        # 1. Introduce your business and what you do there.
        if (reviewArea.find('h5' , string = 'BACKGROUND') != None):
            reviewArea.find_all(text = True)
            file.write(reviewArea.text.encode('utf-8'))

    reviewDriver.close()

driver.close()




