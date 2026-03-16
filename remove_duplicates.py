import pandas as pd

# Excel file read
file_path = 'ebay_products.xlsx'  # or your file name

df = pd.read_excel(file_path)

# Remove duplicates based on 'name' column
# (You can add more columns: ['name', 'price'] if needed)
df_unique = df.drop_duplicates(subset=['name'])

# Save to new Excel file
output_path = 'ebay_products_unique.xlsx'
df_unique.to_excel(output_path, index=False)

print(f"Duplicates removed. Saved to {output_path}")
