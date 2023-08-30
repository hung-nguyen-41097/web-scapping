import requests
from bs4 import BeautifulSoup
from selenium import webdriver
import time
import openpyxl

# Create a new workbook and select the active worksheet
workbook = openpyxl.Workbook()
worksheet = workbook.active

# URL of the page we want to scrape
# url = 'https://clutch.co/vn/web-developers'
url2 = 'https://clutch.co/vn/developers'

# Initiating the webdriver. Parameter includes the path of the webdriver.
driver = webdriver.Chrome()
driver.get(url2)

# This is just to ensure that the page is loaded
time.sleep(5)

html = driver.page_source

# This renders the JS code and stores all
# of the information in static HTML code.

# Now, we could simply apply bs4 to html variable
soup = BeautifulSoup(html, "html.parser")
companyList = soup.find_all('div', {'class': 'rating-reviews sg-rating'})

array = []
line = '\n'

def getAnswerList(questionList):
    answerString = ""
    for question in questionList:
        questionElement = reviewer.find(
            lambda tag: tag.name == "p" and question in tag.text)
        if questionElement is not None:
            answer = questionElement.find_next_sibling()
            # There is a case in developers which it is not a next siblings, but we just ignore it because it is the only case
            if answer is not None:
                match answer.name:
                    case 'ul':
                        for item in answer.find_all("li"):
                            answerString += "- " + item.text + line
                    case _:
                        answerString = answer.text 
                return answerString
    return answerString

def getClientLocations():
    location = ""
    locationElement = reviewer.find('li', attrs={'data-tooltip-content': '<i>Location</i>'})
    if locationElement is not None:
        locationTitle = locationElement.find('span', { 'class': 'sg-text__title' })
        location = locationTitle.text
        return location
    return location 

title1Part1 = "1.1 Please describe your company and your position there."
title1Part2 = "1.2 Introduce your business and what you do there."
title2Part1 = "2.1 How did you select this vendor?"
title2Part2 = "2.2 What were the deciding factors?"
title3 = "3. Location"
title4 = "4. What did you find most impressive or unique about this company?"
title5 = "5. Are there any areas for improvement or something they could have done differently?"

data_array = [
    ["Company name", title1Part1, title1Part2, title2Part1, title2Part2, title3, title4, title5],
] 

for company in companyList:
    reviewHref = company.find('a').get('href')
    currentPage = 0

    while currentPage >= 0: 
        reviewHref = reviewHref.replace('#reviews', '')
        reviewLink = 'https://clutch.co' + reviewHref + '?page=' + str(currentPage)

        reviewDriver = webdriver.Chrome()
        reviewDriver.get(reviewLink)

        time.sleep(1)

        reviewHtml = reviewDriver.page_source
        reviewSoup = BeautifulSoup(reviewHtml, "html.parser")
        
        pagination = reviewSoup.find('ul', {'class': 'sg-pagination'})
        isNextPageExist = pagination.find('button', {'data-type': 'next'})
        
        # the review of a company can come in multiple page, check if the > (next) button exist 
        # if exist, we can go to next page (increase the count by 1)
        # if not, the set it -1 and terminate the loop
        if isNextPageExist is not None: 
            currentPage += 1
        else:
            currentPage = -1
    
        reviewers = reviewSoup.find_all('article', {'class': 'profile-review'})
        companyTitle = reviewSoup.find('h1', { 'class': 'profile-header__title'}).text.strip()

        for reviewer in reviewers:
            # 1. Introduce your business and what you do there.
            question1ListPart1 = [
                "Please describe your company and your position there",
                "Please describe your company and position"
            ]

            question1ListPart2 = [
                "Introduce your business and what you do there",
            ]

            question2ListPart1 = [
                "How did you find",
                "How did you come",
                "How did you select",
            ]

            question2ListPart2 = [
                "Why did you select"
            ]

            question3List = [
                "Location"
            ]

            # 4. What did you find most impressive or unique about this company?
            question4List = [
                "What did you find most impressive"
            ]

            # 5. Are there any areas for improvement or something they could have done differently?
            question5List = [
                "Are there any areas for improvement",
                "Are there any areas they could improve"
            ]

            answer = [
                companyTitle,
                getAnswerList(question1ListPart1),
                getAnswerList(question1ListPart2),
                getAnswerList(question2ListPart1),
                getAnswerList(question2ListPart2),
                getClientLocations(),
                getAnswerList(question4List),
                getAnswerList(question5List)
            ]
            data_array.extend([answer])
        reviewDriver.quit()



# Write dynamic array to cells
for row_idx, row_data in enumerate(data_array, start=1):
    for col_idx, cell_value in enumerate(row_data, start=1):
        cell = worksheet.cell(row=row_idx, column=col_idx, value=cell_value) 
        
        # Set font size to 12px
        font = openpyxl.styles.Font(size=12)
        cell.font = font

        # Align text to the top
        alignment = openpyxl.styles.Alignment(vertical='top', wrap_text=True)
        cell.alignment = alignment

columnWidth = 80
worksheet.column_dimensions["A"].width = columnWidth/4  # Adjust the width of column A
worksheet.column_dimensions["B"].width = columnWidth
worksheet.column_dimensions["C"].width = columnWidth 
worksheet.column_dimensions["D"].width = columnWidth
worksheet.column_dimensions["E"].width = columnWidth 
worksheet.column_dimensions["F"].width = columnWidth
worksheet.column_dimensions["G"].width = columnWidth
worksheet.column_dimensions["H"].width = columnWidth

# Save the workbook to a file
# workbook.save("clutch-web-developers.xlsx")
workbook.save("clutch-developers.xlsx")
driver.quit()