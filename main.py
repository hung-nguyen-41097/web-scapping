from bs4 import BeautifulSoup
from selenium import webdriver
import openpyxl
import json
from selenium.webdriver.chrome.options import Options
from datetime import date
import time

debug_mode = False

def read_json_file(filename):
    with open(filename, 'r') as file:
        return json.load(file)

def get_question_list():
    return read_json_file('meta-data/question-list.json')

def get_column_configurations():
    return read_json_file('meta-data/column-configurations.json')

def get_url_and_worksheet_list(): 
    return read_json_file('meta-data/sheets.json')

def initialize_webdriver(url):
    chrome_options = Options()
    user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.116 Safari/537.36'
    chrome_options.add_argument(f'user-agent={user_agent}')
    chrome_options.add_argument("--headless")  # Enable headless mode

    # Initialize the Chrome webdriver with the configured options
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(url)
    return driver

def get_answer_list(question_list, reviewer):
    new_line = '\n'
    answer_string = ""
    for question in question_list:
        question_element = reviewer.find(
            lambda tag: tag.name == "p" and question in tag.text)
        if question_element is not None:
            answer = question_element.find_next_sibling()
            # There is a case in developers which it is not a next siblings, but we just ignore it because it is the only case
            if answer is not None:
                match answer.name:
                    case 'ul':
                        for item in answer.find_all("li"):
                            answer_string += "- " + item.text + new_line
                    case _:
                        answer_string = answer.text 
                return answer_string
    return answer_string

def get_client_locations(reviewer):
    location = ""
    location_element = reviewer.find('li', attrs={'data-tooltip-content': '<i>Location</i>'})
    if location_element is not None:
        location_title = location_element.find('span', { 'class': 'sg-text__title' })
        location = location_title.text
        return location
    return location 

def scrap_reviewers(driver, question_list):
    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    
    # Find all the company review containers
    company_containers = soup.find_all('div', {'class': 'rating-reviews sg-rating'})

    debug_param = 1
    
    result_list = []
    company_length = len(company_containers)
    for company_container in company_containers:
        # Find and click on the company's review link to access reviews
        review_href = company_container.find('a').get('href')
        review_href = review_href.replace('#reviews', '')

        current_page = 0
        while current_page >= 0:
            review_link = 'https://clutch.co' + review_href + '?page=' + str(current_page)
            print("Review url: " + review_link)
            review_driver = initialize_webdriver(review_link)

            reviewer_html = review_driver.page_source
            reviewer_soup = BeautifulSoup(reviewer_html, "html.parser")

            pagination = reviewer_soup.find('ul', {'class': 'sg-pagination'})
            is_next_page_exist = pagination.find('button', {'data-type': 'next'})
            
            # the review of a company can come in multiple page, check if the > (next) button exist 
            # if exist, we can go to next page (increase the count by 1)
            # if not, the set it -1 and terminate the loop
            if is_next_page_exist is not None: 
                current_page += 1
            else:
                current_page = -1

            # Extract company-specific information (e.g., name, location)
            company_info = extract_company_info(reviewer_soup)

            # scrap reviewer data for the current company's reviews
            reviewers_data = scrap_reviewers_for_company(reviewer_soup, question_list)

            # Add the company information to each reviewer's data
            for reviewer_data in reviewers_data:
                result = company_info + reviewer_data
                result_list.extend([result])
            
            review_driver.quit()

        print("Progress: " + str(debug_param) + '/' + str(company_length))
        debug_param += 1; 
        if(debug_mode):
            return result_list
        
    return result_list

def extract_company_info(company_container):
    # Implement logic to extract company-specific information from the container
    company_name = company_container.find('h1', {'class': 'profile-header__title'}).text.strip()
    company_location = extract_company_location(company_container)
    return [company_name, company_location]

def extract_company_location(company_container):
    # Implement logic to extract the company's location from the container
    location_element = company_container.find('li', attrs={'data-tooltip-content': '<i>Location</i>'})
    if location_element:
        location_title = location_element.find('span', {'class': 'sg-text__title'})
        if location_title:
            return location_title.text
    return ''

def scrap_reviewers_for_company(soup, question_list):
    reviewers_data = []

    # Extract the reviewers' data for the current company
    reviewers = soup.find_all('article', {'class': 'profile-review'})
    
    for reviewer in reviewers:
        answers = []
        
        # Extract answers to questions based on the question list
        for question_key, question_category in question_list.items():
            answer = get_answer_for_question(reviewer, question_category)
            if answer:
                answers.append(answer)
            else:
                answers.append('')
        
        # Append the reviewer's data to the list
        reviewers_data.append(answers)

    return reviewers_data

def get_answer_for_question(reviewer, question_category):
    # Implement logic to extract answers based on question text
    for question_text in question_category:
        question_element = reviewer.find(lambda tag: tag.name == "p" and question_text in tag.text)
        if question_element:
            answer_element = question_element.find_next_sibling()
            if answer_element:
                return extract_answer_from_element(answer_element)

def extract_answer_from_element(answer_element):
    # Implement logic to extract the answer text from the element
    # This may involve handling different HTML structures for answers
    answerString = ''
    match answer_element.name:
        case 'ul':
            for item in answer_element.find_all("li"):
                answerString += "- " + item.text + '\n'
        case _:
            answerString = answer_element.text 
    return answerString

def write_data_to_excel(worksheet, data):
    today = date.today()

    worksheet.cell(row = 1, column = 1, value = 'Date')
    worksheet.cell(row = 1, column = 2, value = today)
    # Implement logic to write data to the Excel worksheet
    for row_idx, row_data in enumerate(data, start = 1):  # Start from the second row
        for col_idx, cell_value in enumerate(row_data, start = 1):
            worksheet.cell(row = row_idx + 1, column = col_idx, value = cell_value)

    # Set font size and alignment
    for row in worksheet.iter_rows(min_row = 1, max_row=worksheet.max_row):
        for cell in row:
            cell.font = openpyxl.styles.Font(size=12)
            cell.alignment = openpyxl.styles.Alignment(vertical = 'top', wrap_text = True)

def format_excel(worksheet, excel_configurations):
    for excel_configuration in excel_configurations: 
        worksheet.column_dimensions[excel_configuration['column']].width = excel_configuration['width']

def scrap_url(worksheet, url): 
    # Initialize the WebDriver
    driver = initialize_webdriver(url)

    # scrap data
    question_list = get_question_list()
    excel_configurations = get_column_configurations()
    company_data = scrap_reviewers(driver, question_list)
    question_headers = [item["question"] for item in excel_configurations]

    final_result = [question_headers] 
    final_result.extend(company_data)

    write_data_to_excel(worksheet, final_result)
    format_excel(worksheet, excel_configurations)

    
    driver.quit()

def main():
    # Initialize the workbook and worksheet
    start_time = time.time()
    workbook = openpyxl.Workbook()

    # Remove the default (active) sheet
    default_sheet = workbook.active
    workbook.remove(default_sheet)

    sheets = get_url_and_worksheet_list()

    for sheet in sheets:
        print("Getting from: " + sheet["url"])
        worksheet = workbook.create_sheet(sheet["title"])
        scrap_url(worksheet, sheet["url"])
        print('\n')

    # Save and clean up
    workbook.save("result/clutch.xlsx")
    duration = time.time() - start_time
    print('Duration:', time.strftime("%H:%M:%S",time.gmtime(duration)))

if __name__ == "__main__":
    main()
