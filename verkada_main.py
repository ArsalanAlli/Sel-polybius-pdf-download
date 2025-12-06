import pandas as pd # To read the sitemap.csv file
import requests     # to download the pdfs
from selenium import webdriver # To open the Java enabled pages
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import to_excel # Custom function to save the data to csv
import os # to get and set the file path
import re # to match the expressions i.e. urls etc
from page_scroll import scroll_infinite as scroll


chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument('--log-level=3')
chrome_options.add_argument("--window-size=1920x1080")
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=chrome_options) # Selenium webdriver to open the pages

# Read the sitemap.csv to get the list of all the URLs
sitemap_file = "sitemap.csv"
# Read the CSV file
df = pd.read_csv(sitemap_file)

# Assuming the URLs are in a column named 'URL'
urls = df['URL'].tolist()       # Get all the urls form CSV file
# print(urls)
# urls = ['https://www.verkada.com/']
total_urls = len(urls)
start_url_number = 1
for url in urls:
    print(f"Getting info from url {start_url_number} of {total_urls}")
    page_text = []  # Save final data in this list that will be sent to csv
    # check if URL matches the url that contntains a PDF file
    if re.search(r'https://www\.verkada\.com/docs', url): # IF URL contains PDF
        save_directory = 'pdfs/' # directory where PDFs will be stored
        # Ensure the directory exists
        os.makedirs(save_directory, exist_ok=True)
        # Fetch the PDF url
        driver.get(url)
        page_source = driver.page_source # Get the source of the page and look for original PDF link
        pattern = r"https://docs\.verkada\.com/docs/.*?\.pdf"
        pdf_url = re.findall(pattern, page_source)[0]
        print(pdf_url) # URL that contains the PDF file
        # Open the url of pdf file
        response = requests.get(pdf_url)
        # # Check if the request was successful
        if response.status_code == 200:
            # Extract the file name from the URL
            url_parts = pdf_url.split('/')
            file_name = url_parts[-1]

            file_path = os.path.join(save_directory, file_name)
            # Read the contents of the file and write to pdf
            with open(file_path, 'wb') as file:
                file.write(response.content)
            print(f"File saved successfully at {file_path}")

    else:       # To get the text of Non-Pdf page
        driver.get(url)
        driver.implicitly_wait(10)
        scroll(driver)
        text_content = driver.execute_script("return document.body.innerText")
        try:
            page_title = driver.title
        except Exception as e:
            page_title = ''
        final_data = {
            "url" : url,
            "page title" : page_title,
            "page_text" : text_content
        }
        page_text.append(final_data)
        to_excel.save_to_excel("page_info.csv", page_text)
    start_url_number += 1







