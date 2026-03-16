import pandas as pd

# Read all site data (update file names as needed)
eb = pd.read_excel('ebay_products_sorted.xlsx', engine='openpyxl')
# Add your Walmart and local site Excel file names here:
try:
    wm = pd.read_excel('walmart_products_sorted.xlsx', engine='openpyxl')
except FileNotFoundError:
    wm = pd.DataFrame(columns=['name', 'price'])
try:
    local = pd.read_excel('local_products_sorted.xlsx', engine='openpyxl')
except FileNotFoundError:
    local = pd.DataFrame(columns=['name', 'price'])

# Clean/normalize name columns (simple lower-case, strip spaces)
eb['name_clean'] = eb['name'].str.lower().str.strip()
wm['name_clean'] = wm['name'].str.lower().str.strip()
local['name_clean'] = local['name'].str.lower().str.strip()

# Merge on name_clean (outer join for all laptops)
comparison = eb[['name', 'price', 'name_clean']].merge(
    wm[['price', 'name_clean']], on='name_clean', how='outer', suffixes=('_ebay', '_walmart')
).merge(
    local[['price', 'name_clean']], on='name_clean', how='outer'
)
comparison.rename(columns={'price': 'price_local'}, inplace=True)

# Drop name_clean column
comparison.drop('name_clean', axis=1, inplace=True)

# Save to Excel
comparison.to_excel('comparison.xlsx', index=False)

print("Comparison table created as comparison.xlsx. Add Walmart/local data for full comparison.")
