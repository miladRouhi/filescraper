import os
import time
import requests as rs
from urllib.parse import urlparse
from bs4 import BeautifulSoup as bs
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

userFileType = ""

def setInpout():
    website = input("Site Domain: ")
    fileType = input("fileType: ")
    global userFileType
    userFileType = fileType
    return website, fileType

def createURL():
    website, fileType = setInpout()
    return f"https://www.google.com/search?q=site%3A{website}+filetype%3A{fileType}&num=10&sca_esv=2b402440a197c26d&hl=en&sxsrf=AE3TifP_AxgVIjtthh5dvFvOBuyOS75kYg%3A1761890257391&source=hp&ei=0U8Eaa-HFpqakdUP74XZqAo&iflsig=AOw8s4IAAAAAaQRd4aaf74SfLCChH3lDa-soG4B6mhlY&ved=0ahUKEwjvs7HX4M2QAxUaTaQEHe9CFqUQ4dUDCBc&uact=5&oq=site%3Adehlinks.ir+filetype%3Apdf&gs_lp=Egdnd3Mtd2l6Ih1zaXRlOmRlaGxpbmtzLmlyIGZpbGV0eXBlOnBkZkj6BFAAWABwAHgAkAEAmAGQAqABkAKqAQMyLTG4AQPIAQD4AQL4AQGYAgCgAgCYAwCSBwCgBy2yBwC4BwDCBwDIBwA&sclient=gws-wiz"

def loadOptions():
    options = Options()
    options.add_argument("--user-data-dir=C:/Users/amitis/AppData/Local/Google/Chrome/User Data/Default") #Your chrome profile address
    options.add_argument("--profile-directory=Default");
    options.add_argument("--disable-extensions");
    return options

def request():
    try:
        url = createURL()
        driver = webdriver.Chrome(executable_path="chromedriver.exe",options=loadOptions())
        driver.get(url)
        time.sleep(5)
        driver.execute_script("return document.getElementsByTagName('html')[0].innerHTML")
        return driver.page_source
    except:
        return 0

def findFiles():
    try:
        response = request()
        if (response == 0):
            return 0
        soup = bs(response, "html.parser")
        files =  soup.find_all("a" , class_="zReHs")
        if files == []:
            return 1
        counter = 1
        for file in files:
            link = file['href']
            fileName = fileNameParser(link)
            if fileName == 0:
                continue
            print(f"Downloading file {counter}...") 
            downloadStatus = downloadFile(link, fileName)
            if downloadStatus == 0:
                print(f"Can not download file {counter}...") 
            else:  
                print(f"Downloading file {counter} finished") 
                counter = counter + 1
        return 2
    except:
        return -1

def fileNameParser(link):
    try:
        parsedLink = urlparse(link)
        fileName = os.path.basename(parsedLink.path)
        return fileName
    except:
        return 0

def downloadFile(link, fileName):  
    try:
        headers = {"User-agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/47.0.2526.80 Safari/537.36"}
        response = rs.get(link, headers=headers)
        if response.status_code != 200:
            return 0
        with open(f"download/{fileName}" , 'wb') as file:
            file.write(response.content)
        return 1
    except:
        return 0;

def start():
    result = findFiles()
    if result == 2:
        print("All Done!")
    elif result == 1:
        print("There is no file to download!")
    elif result == 0:
        print("Request can not be sent!")
    elif result == -1:
        print("An error occured when finding files!")

if __name__ == "__main__":
    start()
