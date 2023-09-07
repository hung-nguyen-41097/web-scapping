# Web scrapping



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
- Install request: 
```
pip install requests
```
- Install openpyxl to print the result to excel file: 
```
pip install requests
```

### Run 
Print to the txt file
```
python3 scrap.py
```
- Waiting for the code to loop through and open all the items (websites).
- The result is in clutch-web-developers.txt 

Print to the excel file
```
python3 scrap-excel.py
```
- Waiting for the code to loop through and open all the items (websites).
- The result is in clutch-web-developers.xlsx. This is for getting the data in https://clutch.co/vn/web-developers
- For getting the data in https://clutch.co/vn/developers, you need to change the url to url2, and change the file name to clutch-developer.xlsx 
