import os
from automation_tasks import organize_images, extract_emails, scrape_page_title

def main():
    print("="*40)
    print(" CODEALPHA TASK AUTOMATION SUITE ")
    print("="*40)
    
    while True:
        print("\nChoose an Automation Task:")
        print("1. Organize Images (.jpg, .png) in a folder")
        print("2. Extract Emails from a text file")
        print("3. Scrape Website Title")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            path = input("Enter the directory path to organize: ").strip()
            if os.path.isdir(path):
                count = organize_images(path)
                print(f"\nSuccess! Total files moved: {count}")
            else:
                print("Invalid directory path.")
                
        elif choice == '2':
            infile = input("Enter the source .txt file path: ").strip()
            outfile = "extracted_emails.txt"
            count = extract_emails(infile, outfile)
            if count >= 0:
                print(f"\nSuccess! {count} unique emails saved to {outfile}")
                
        elif choice == '3':
            url = input("Enter the URL to scrape (e.g., https://www.google.com): ").strip()
            if not url.startswith('http'):
                url = 'https://' + url
            print("\nFetching title...")
            title = scrape_page_title(url)
            print(f"Page Title: {title}")
            
        elif choice == '4':
            print("Exiting Automation Suite. Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1-4.")

if __name__ == "__main__":
    main()
