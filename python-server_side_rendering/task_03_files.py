#!/usr/bin/python3
import csv
import json
import os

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


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source not in ('json', 'csv'):
        return render_template('product_display.html',
                               error='Wrong source', products=[])

    if source == 'json':
        items = read_json_products(os.path.join(BASE_DIR, 'products.json'))
    else:
        items = read_csv_products(os.path.join(BASE_DIR, 'products.csv'))

    if product_id is not None:
        items = [item for item in items if str(item['id']) == product_id]
        if not items:
            return render_template('product_display.html',
                                   error='Product not found', products=[])

    return render_template('product_display.html', error=None, products=items)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
