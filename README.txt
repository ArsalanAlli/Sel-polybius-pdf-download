Hi, Please follow below mentinoed steps in order for proper execution of the code.


************* File Description ****************************
1. verkada_main.py
	The code in this file has all the code related to scraping URLs and then saving the files in PDF formate and saving the text data in spreadsheet.
2. sitemap.py
	The code in this file will extract all the URL in sitemap.xml page.
3. to_excel.py
	The code in this file will except 'filename' and 'data' as arguments and save the data in excel spreadsheet. 
4. page_scroll.py
	The code in this file will scroll the pages till the end of the page, before reading its contents.
5. Requirements.txt
	This file containts all the packages that need to be installed in system for the provided code to run. Install the packages with "pip install -r requirements.txt" command.
***********************************************************



************************Code Execution Process*********************************************************


1. Keep all the files with .py extension in same directory.

2. Install all the packages mentioned in requirements.txt file with command "pip install -r requirements.txt"

3. After everyting is set up. Run then code in file "sitemap.py"
	This will generate a csv file in the same directory having all the URL in sitemap.xml webpage.

4. when sitemap.py is present in the same directory, next step is to run the code in "verkada_main.py" file.
	This will scrape each URLs from sitemap.csv and in case of PDF it will save PDF in a separate directory called "pdfs" 
	and in case of other URLs it will save the webpage text in another csv called "page_info.csv".
	If information is not properly displayed, please selcet all the contents and press "Word Wrap" option couple of times. 

5. This willl take some time as each and every page will be opened and scraped. It also depends on your resources i.e. compute and Internet connection.


**********************************************************************************************************