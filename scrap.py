import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

# May not need print into console
# Cannot find the way to get data from tuple as it was in byte form

# URL of the page we want to scrape
url = 'https://clutch.co/vn/web-developers'

# Initiating the webdriver. Parameter includes the path of the webdriver.
driver = webdriver.Chrome()
driver.get(url)

# This is just to ensure that the page is loaded
time.sleep(5)

html = driver.page_source

# This renders the JS code and stores all
# of the information in static HTML code.

# Now, we could simply apply bs4 to html variable
soup = BeautifulSoup(html, "html.parser")
companyList = soup.find_all('div', {'class': 'rating-reviews sg-rating'})

# job_profiles = all_divs.find_all('a')
file = open("clutch-web-developers.txt", 'wb')
array = []
line = '\n'

def getAnswerList(title, questionList):
    for question in questionList:
        questionElement = reviewer.find(
            lambda tag: tag.name == "p" and question in tag.text)
        if questionElement is not None:
            file.write((title + line).encode('utf-8'))
            answer = questionElement.find_next_sibling()
            match answer.name:
                case 'ul':
                    for item in answer.find_all("li"):
                        file.write(("- " + item.text + line).encode('utf-8'))
                case _:
                    file.write((answer.text + line).encode('utf-8'))
            file.write(line.encode('utf-8'))
            return


for company in companyList:
    reviewHref = company.find('a').get('href')
    reviewLink = 'https://clutch.co' + reviewHref

    reviewDriver = webdriver.Chrome()
    reviewDriver.get(reviewLink)

    time.sleep(1)

    reviewHtml = reviewDriver.page_source
    reviewSoup = BeautifulSoup(reviewHtml, "html.parser")
    reviewers = reviewSoup.find_all('article', {'class': 'profile-review'})

    for reviewer in reviewers:
        # 1. Introduce your business and what you do there.
        question1ListPart1 = [
            "Please describe your company and your position there",
            "Please describe your company and position"
        ]

        title1Part1 = "1.1 Please describe your company and your position there."
        getAnswerList(title1Part1, question1ListPart1)


        question1ListPart2 = [
            "Introduce your business and what you do there",
        ]
        title1Part2 = "1.2 Introduce your business and what you do there."
        getAnswerList(title1Part2, question1ListPart2)

        question2ListPart1 = [
            "How did you find",
            "How did you come"
        ]
        title2Part1 = "2.1 How did you select this vendor?"
        getAnswerList(title2Part1, question2ListPart1)

        question2ListPart2 = [
            "Why did you select"
        ]
        title2Part2 = "2.2 What were the deciding factors?"
        getAnswerList(title2Part2, question2ListPart2)

        # 4. What did you find most impressive or unique about this company?
        question4List = [
            "What did you find most impressive or unique about this company"
        ]
        title4 = "4. What did you find most impressive or unique about this company?"
        getAnswerList(title4, question4List)

        # 5. Are there any areas for improvement or something they could have done differently?
        question5List = [
            "Are there any areas for improvement or something"
        ]
        title5 = "5. Are there any areas for improvement or something they could have done differently?"
        getAnswerList(title5, question5List)

    reviewDriver.close()

driver.close()
