from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd


chrome_path = 'chromedriver.exe'
url = 'https://www.walmart.com/search/?query=laptop'

service = Service(chrome_path)
driver = webdriver.Chrome(service=service)
driver.get(url)

# Wait for Walmart product card to load (using anchor selector)
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'a.w-100.h-100.z-1.hide-sibling-opacity.absolute'))
)


import re

products = []
for item in driver.find_elements(By.CSS_SELECTOR, 'a.w-100.h-100.z-1.hide-sibling-opacity.absolute'):
    print(item.text)  # Debug: see if any text is extracted
    try:
        name = item.find_element(By.CSS_SELECTOR, 'h3').text
        price_match = re.search(r'\$(\d+[,.]?\d*)', name)
        price = price_match.group(1).replace(',', '') if price_match else None
        name_clean = re.sub(r'\$\d+[,.]?\d*.*', '', name).strip()
        if name_clean and price:
            products.append({'name': name_clean, 'price': price})
    except Exception:
        pass

driver.quit()
df = pd.DataFrame(products)
if not df.empty and 'price' in df.columns:
    df['price'] = df['price'].astype(str).str.replace(',', '').str.replace(' ', '')
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df = df.drop_duplicates(subset=['name'])
    df = df.sort_values(by='price', ascending=True)
df.to_excel('walmart_products_sorted.xlsx', index=False)
driver.quit()
