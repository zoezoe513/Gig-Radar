import random
import time
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from sqlalchemy import text

from database import SessionLocal, engine
from models import Job

def ensure_schema():
    """
    Ensure the job_url column exists in the database.
    SQLite doesn't support 'CREATE OR REPLACE', so we manually try to alter it.
    """
    with engine.connect() as conn:
        try:
            conn.execute(text("ALTER TABLE jobs ADD COLUMN job_url VARCHAR;"))
            conn.commit()
            print("Added job_url column to jobs table.")
        except Exception as e:
            # Column already exists or table is missing
            pass

def scrape_kijiji():
    urls_to_scrape = [
            "https://www.kijiji.ca/b-part-time-student-jobs/canada/c59l0",     # 👑 Part-time / Students (兼职/学生 - 零工核心)
            "https://www.kijiji.ca/b-general-labour-jobs/canada/c149l0",       # 👷 General Labour (普工/体力活)
            "https://www.kijiji.ca/b-cleaning-housekeeper-jobs/canada/c146l0", # 🧹 Cleaning / Housekeeping (保洁/家政)
            "https://www.kijiji.ca/b-construction-trades-jobs/canada/c45l0",   # 🔨 Construction & Trades (建筑/技工)
            "https://www.kijiji.ca/b-customer-service-jobs/canada/c145l0",     # ☎️ Customer Service (客服)
            "https://www.kijiji.ca/b-driver-security-jobs/canada/c148l0",      # 🚗 Driver & Security (司机/安保)
            "https://www.kijiji.ca/b-bar-food-hospitality/canada/c60l0",       # 🍔 Food & Hospitality (餐饮/酒店)
            "https://www.kijiji.ca/b-programmers-computer-jobs/canada/c54l0",  # 💻 Tech & IT (程序员/接私活)
            "https://www.kijiji.ca/b-office-manager-receptionist-jobs/canada/c46l0", # 📁 Admin / Office (文职/前台)
            "https://www.kijiji.ca/b-sales-retail-jobs/canada/c47l0",          # 🛍️ Sales & Retail (销售/零售/店员)
            "https://www.kijiji.ca/b-childcare-nanny-jobs/canada/c48l0"        # 👶 Childcare & Nanny (保姆/看护)
        ]
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        db = SessionLocal()
        jobs_added = 0
        
        for base_url in urls_to_scrape:
            print(f"\nStarting category: {base_url}")
            
            for page_num in range(1, 3):
                print(f"Scraping page {page_num}...")
                
                if page_num == 1:
                    current_url = base_url
                else:
                    parts = base_url.split('/canada/')
                    current_url = f"{parts[0]}/canada/page-{page_num}/{parts[1]}"
                    
                try:
                    page.goto(current_url, wait_until="domcontentloaded", timeout=30000)
                except Exception as e:
                    print(f"Timeout or error loading page {page_num} for {base_url}: {e}")
                    print("Skipping to the next page...")
                    continue
                
                # Wait for content to load and settle
                page.wait_for_timeout(5000)
                
                html = page.content()
                soup = BeautifulSoup(html, 'html.parser')
                
                # Find all <a> tags where the href attribute contains /v- (Kijiji's universal URL pattern for a listing)
                listings = soup.find_all('a', href=lambda href: href and '/v-' in href)
                
                print(f"Found {len(listings)} potential job links on page {page_num}")
                
                processed_urls = set()
                
                for item in listings:
                    try:
                        title = item.text.strip()
                        # Skip empty links
                        if not title:
                            continue
                            
                        job_url = item.get('href', '')
                        if not job_url.startswith('http'):
                            job_url = "https://www.kijiji.ca" + job_url
                            
                        # Skip duplicates on the same page
                        if job_url in processed_urls:
                            continue
                        processed_urls.add(job_url)
                        
                        # Grab parent container's full text for description/location fallback
                        parent = item.parent
                        # Go up a few levels to capture the whole card's text
                        for _ in range(3):
                            if parent and parent.parent:
                                parent = parent.parent
                                
                        description = parent.text.strip().replace('\n', ' ') if parent else "No details available."
                        
                        # Deduplication check in the database
                        existing_job = db.query(Job).filter(Job.job_url == job_url).first()
                        if existing_job:
                            continue
                            
                        new_job = Job(
                            title=title,
                            description=description,
                            requirements=description,
                            location="Canada", # Fallback since we can't reliably parse location in fuzzy mode
                            salary="Depends on Experience", # Fallback
                            posted_by="Kijiji (External)",
                            job_url=job_url
                        )
                        db.add(new_job)
                        db.commit()
                        jobs_added += 1
                        
                    except Exception as e:
                        print(f"Failed to parse an item: {e}")
                        db.rollback()
                        
                # Delay between pages
                time.sleep(random.uniform(5, 8))
                
        print(f"\nScraping completed. Added {jobs_added} total new real jobs across all categories!")
        db.close()
        browser.close()

if __name__ == "__main__":
    ensure_schema()
    scrape_kijiji()
