# python-server_side_rendering

## 0. Creating a Simple Templating Program

- `task_00_intro.py`: `generate_invitations(template, attendees)` validates its inputs, replaces `{name}`, `{event_title}`, `{event_date}` and `{event_location}` with each attendee's values (or "N/A" when missing), and writes one `output_X.txt` file per attendee.

## 1. Creating a Basic HTML Template in Flask

- `task_01_jinja.py`: Flask app with routes `/`, `/about` and `/contact`, each rendering a template with `render_template`.
- `templates/header.html` and `templates/footer.html`: shared components with the navigation links (Home, About, Contact) and the copyright footer, included with `{% include %}`.
- `templates/index.html`, `templates/about.html` and `templates/contact.html`: pages that include the header and footer, with their own `h1` and paragraph.

## 2. Creating a Dynamic Template with Loops and Conditions in Flask

- `task_02_logic.py`: Flask app with the `/items` route, which reads `items.json` with the `json` module and passes the list to `items.html`.
- `items.json`: data file with the list of items.
- `templates/items.html`: "Items List" page with a `{% for %}` loop that renders each item in a `ul`, and a `{% if %}` that shows "No items found" when the list is empty.

## 3. Displaying Data from JSON or CSV Files in Flask

- `task_03_files.py`: `/products` route that reads `products.json` or `products.csv` depending on the `source` query parameter, filters by the optional `id`, and shows "Wrong source" or "Product not found" when needed.
- `products.json` and `products.csv`: the same two products in each format.
- `templates/product_display.html`: table with Name, Category and Price, or the error message.

## 4. Extending Dynamic Data Display to Include SQLite in Flask

- `task_04_db.py`: `/products` route with a `LOADERS` table for `json`, `csv` and `sql`. The `sql` source reads the `Products` table of `products.db` with `sqlite3`, and database or file errors show "Could not read data source".
- `products.db`: SQLite database with the `Products` table and the two example products.
