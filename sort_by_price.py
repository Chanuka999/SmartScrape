import pandas as pd

# Excel file read
file_path = 'ebay_products_unique.xlsx'  # or your file name

df = pd.read_excel(file_path)

df['price'] = df['price'].replace(',', '', regex=True)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Price column clean (remove commas, spaces, convert to numeric)
df['price'] = df['price'].astype(str).str.replace(',', '').str.replace(' ', '')
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Sort by price ascending
sorted_df = df.sort_values(by='price', ascending=True)

# Save to new Excel file
output_path = 'ebay_products_sorted.xlsx'
sorted_df.to_excel(output_path, index=False)

print(f"Sorted by price. Saved to {output_path}")
