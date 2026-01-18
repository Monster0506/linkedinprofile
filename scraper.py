import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

def scrape_linkedin_profile(profile_url):
    """
    Scrapes the given LinkedIn profile URL using Selenium.
    Returns the raw text content of the body.
    """
    print(f"Starting scraper for: {profile_url}")
    
    # Setup Chrome options
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Commented out to allow manual login if needed
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get(profile_url)
        
        print("Please log in manually if prompted. Waiting for 130 seconds to allow for login and loading...")
        time.sleep(130) # ample time to login or load
        
        # Scroll to bottom to ensure dynamic content loads
        print("Scrolling page...")
        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
            
        print("Page loaded. Extracting content...")
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        # Extract text - simple approach to get all relevant text
        # In a robust scraper, we'd target specific classes, but LinkedIn changes them often.
        text_content = soup.get_text(separator='\n', strip=True)
        
        return text_content
        
    except Exception as e:
        print(f"Error occurred: {e}")
        return None
    finally:
        driver.quit()

if __name__ == "__main__":
    # Test
    url = input("Enter LinkedIn URL to test: ")
    data = scrape_linkedin_profile(url)
    print(data[:500])
