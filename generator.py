import os
from openai import OpenAI

def generate_website_content(profile_text, api_key):
    """
    Generates a personal website HTML based on the provided profile text using an LLM.
    """
    client = OpenAI(api_key=api_key)
    
    prompt = f"""
    You are a professional web developer. 
    I will provide you with the raw text content scraped from a LinkedIn profile. 
    Your task is to generate a complete, single-file HTML personal portfolio website based on this data.
    
    Requirements:
    1. **Design**: Modern, clean, responsive, and professional. Use internal CSS for styling (no external CSS files).
    2. **Sections**:
       - Header/Hero: Name and a professional tagline.
       - About: Summary of the person.
       - Experience: List work history with dates and descriptions.
       - Education: Schools and degrees.
       - Skills: A list or tags of skills found.
       - Contact: Placeholder or link to LinkedIn.
    3. **Content**: Extract relevant information from the provided text. Ignore navigation elements, "People also viewed", or other scraping artifacts.
    4. **Output**: Return ONLY the HTML code. Do not wrap it in markdown code blocks (```html ... ```). Just the raw HTML.
    
    Here is the profile text:
    
    {profile_text[:15000]} 
    """
    # Truncated text to avoid token limits if very large, though 15k chars is usually fine for modern models.
    
    print("Sending request to LLM...")
    response = client.chat.completions.create(
        model="gpt-4o", # Or gpt-4-turbo, etc.
        messages=[
            {"role": "system", "content": "You are a helpful assistant that writes HTML code."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    
    content = response.choices[0].message.content
    
    # Simple cleanup if the LLM wraps in code blocks despite instructions
    if content.startswith("```html"):
        content = content[7:]
    if content.startswith("```"):
        content = content[3:]
    if content.endswith("```"):
        content = content[:-3]
        
    return content.strip()
