import os
import shutil
import re
import requests

def organize_images(source_dir):
    """Moves all .jpg, .jpeg, and .png files to a new 'Organized_Images' folder."""
    target_dir = os.path.join(source_dir, "Organized_Images")
    
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        
    formats = ('.jpg', '.jpeg', '.png')
    count = 0
    
    for filename in os.listdir(source_dir):
        if filename.lower().endswith(formats):
            source_path = os.path.join(source_dir, filename)
            target_path = os.path.join(target_dir, filename)
            
            # Avoid moving files already in the target folder
            if os.path.isfile(source_path):
                shutil.move(source_path, target_path)
                print(f"Moved: {filename}")
                count += 1
                
    return count

def extract_emails(input_file, output_file):
    """Extracts all email addresses from a text file using Regex."""
    # Email regex pattern
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    try:
        with open(input_file, 'r') as f:
            content = f.read()
            
        emails = re.findall(email_pattern, content)
        # Remove duplicates
        unique_emails = sorted(list(set(emails)))
        
        with open(output_file, 'w') as f:
            for email in unique_emails:
                f.write(email + '\n')
                
        return len(unique_emails)
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
        return -1

def scrape_page_title(url):
    """Scrapes the title of a webpage."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Simple regex to find <title> tag content
        title_match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE)
        
        if title_match:
            return title_match.group(1)
        else:
            return "No title tag found."
    except Exception as e:
        return f"Failed to scrape: {e}"
