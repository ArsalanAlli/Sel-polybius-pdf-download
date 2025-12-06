import time
def scroll_infinite(driver):
    # Scroll down the page repeatedly until no more content is loaded (you can modify the depth or limit as needed)

    SCROLL_PAUSE_TIME = 0.5
    last_height = driver.execute_script("return document.body.scrollHeight")
    # print_text_with_ellipsis("Please wait while we gather information", 0.5)
    # print("Getting info..")
    while True:
        # Scroll down to the bottom
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        # Wait to load the page
        time.sleep(SCROLL_PAUSE_TIME)

        # Calculate new scroll height and compare with last scroll height
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height