from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    # Try to load any available Excel file
    import os
    for fname in [
        'ebay_products_sorted.xlsx',
        'ebay_products.xlsx',
        'walmart_products_sorted.xlsx',
        'walmart_products.xlsx',
        'products_sorted.xlsx',
        'products.xlsx'
    ]:
        if os.path.exists(fname):
            df = pd.read_excel(fname)
            html_table = df.to_html(index=False)
            return render_template_string(f"""
                <html>
                <head><title>Product Data</title></head>
                <body>
                    <h1>{fname}</h1>
                    {{% raw %}}{{{{ table|safe }}}}{{% endraw %}}
                </body>
                </html>
            """, table=html_table)
    return "No Excel file found in the project directory. Please run a scraper first."

if __name__ == '__main__':
    app.run(debug=True)
