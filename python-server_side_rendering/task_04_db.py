#!/usr/bin/python3
import csv
import json
import os
import sqlite3

from flask import Flask, render_template, request

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_json_products(path):
    with open(path, encoding='utf-8') as file:
        return json.load(file)


def read_csv_products(path):
    with open(path, encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        return [
            {
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price']),
            }
            for row in reader
        ]


def read_sql_products(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            'SELECT id, name, category, price FROM Products').fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


LOADERS = {
    'json': (read_json_products, 'products.json'),
    'csv': (read_csv_products, 'products.csv'),
    'sql': (read_sql_products, 'products.db'),
}


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source not in LOADERS:
        return render_template('product_display.html',
                               error='Wrong source', products=[])

    loader, filename = LOADERS[source]
    try:
        items = loader(os.path.join(BASE_DIR, filename))
    except (OSError, ValueError, KeyError, sqlite3.Error):
        return render_template('product_display.html',
                               error='Could not read data source',
                               products=[])

    if product_id is not None:
        items = [item for item in items if str(item['id']) == product_id]
        if not items:
            return render_template('product_display.html',
                                   error='Product not found', products=[])

    return render_template('product_display.html', error=None, products=items)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
