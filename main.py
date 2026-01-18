import os
import sys
from scraper import scrape_linkedin_profile
from generator import generate_website_content

def main():
    print("=== LinkedIn to Personal Site Generator ===")
    
    # 1. Get configuration
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        api_key = input("Enter your OpenAI API Key: ").strip()
        if not api_key:
            print("API Key is required.")
            sys.exit(1)
            
    linkedin_url = input("Enter the LinkedIn Profile URL to scrape: ").strip()
    if not linkedin_url:
        print("URL is required.")
        sys.exit(1)
        
    # 2. Scrape
    print(f"\n--- Step 1: Scraping {linkedin_url} ---")
    print("NOTE: A browser window will open. Please log in if requested.")
    profile_text = scrape_linkedin_profile(linkedin_url)
    
    if not profile_text:
        print("Scraping failed or returned no text.")
        sys.exit(1)
        
    print(f"\nScraping complete. Extracted {len(profile_text)} characters.")
    
    # 3. Generate
    print("\n--- Step 2: Generating Website ---")
    html_content = generate_website_content(profile_text, api_key)
    
    if not html_content:
        print("Generation failed.")
        sys.exit(1)
        
    # 4. Save
    output_file = "index.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"\nSuccess! Website generated at: {os.path.abspath(output_file)}")
    print("Open this file in your browser to view your new personal site.")

if __name__ == "__main__":
    main()
