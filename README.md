# Web scrapping

This project provides a lightweight, configurable Python-based web scraper that extracts structured data from target websites and exports the results to Excel files.

## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/ee/gitlab-basics/add-file.html#add-a-file-using-the-command-line) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.fabatechnology.com/hungnt1/web-scrapping.git
git branch -M main
git push -uf origin main
```

## Installation and run

- Install python 3

### Install libraries

- Install beautiful soup:

```
pip install beautifulsoup4
```

- Install selenium to get dynamic website content:

```
pip install selenium
```

- Install openpyxl to print the result to excel file:

```
pip install openpyxl
```

### Run

Print to the excel file

```
python3 main.py
```

- Waiting for the code to loop through and open all the items (websites).
- The result is in result/clutch.xlsx.
- The first sheet is for getting the data in https://clutch.co/vn/web-developers
- The second sheet is for getting the data in https://clutch.co/vn/developers
- The debug mode is used when developing to get limited amount of data
