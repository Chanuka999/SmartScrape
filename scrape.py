
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import pandas as pd



from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import pandas as pd

chrome_path = 'chromedriver.exe'
url = 'https://www.amazon.com/s?k=laptop'

service = Service(chrome_path)
driver = webdriver.Chrome(service=service)
driver.get(url)

products = []
for item in driver.find_elements('css selector', '.s-result-item'):
    try:
        name = item.find_element('css selector', 'h2').text
        price = item.find_element('css selector', '.a-price-whole').text
        products.append({'name': name, 'price': price})
    except Exception:
        pass


df = pd.DataFrame(products)
# Price column clean (remove commas, spaces, convert to numeric)
df['price'] = df['price'].astype(str).str.replace(',', '').str.replace(' ', '')
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Remove unwanted rows (e.g., 'Customers frequently viewed')
df = df[~df['name'].str.contains('Customers frequently viewed', case=False, na=False)]
# Sort by price ascending
sorted_df = df.sort_values(by='price', ascending=True)
sorted_df.to_excel('products_sorted.xlsx', index=False)
sorted_df.to_excel('ebay_products_sorted.xlsx', index=False)
driver.quit()
