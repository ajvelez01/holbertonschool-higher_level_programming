# javascript-dom_manipulation

## 0. Color Me

- `0-script.js`: selects the `header` element with `document.querySelector` and sets its text color to `#FF0000` through `style.color`.
- `0-main.html`: test page that loads `0-script.js` at the end of the body.

## 1. Click and turn red

- `1-script.js`: selects `#red_header` and, on `click`, sets the `header` text color to `#FF0000` with `addEventListener`.
- `1-main.html`: test page with a `div` whose id is `red_header`.

## 2. Add .red class

- `2-script.js`: selects `#red_header` and, on `click`, adds the `red` class to the `header` with `classList.add`.
- `2-main.html`: test page with a `.red` style and the same `div` with id `red_header`.

## 3. Toggle classes

- `3-script.js`: on `click` over `#toggle_header`, calls `classList.toggle` for `red` and then for `green`, so the `header` always keeps exactly one of them.
- `3-main.html`: test page with `.red` and `.green` styles and a `header` that starts with the `green` class.

## 4. List of elements

- `4-script.js`: on `click` over `#add_item`, creates a `li` with the text `Item` using `createElement` and appends it to the `ul.my_list` with `appendChild`.
- `4-main.html`: test page with the `#add_item` button and a `ul` with class `my_list`.

## 5. Change the text

- `5-script.js`: on `click` over `#update_header`, replaces the text of the `header` with `New Header!!!` using `textContent`.
- `5-main.html`: test page with the `#update_header` element and a `header`.

## 6. Star Wars character

- `6-script.js`: uses the Fetch API to request character 5 from the SWAPI, parses the JSON with `response.json()` and writes `name` into `#character` with `textContent`.
- `6-main.html`: test page with an empty `div` whose id is `character`.

## 7. Star Wars movies

- `7-script.js`: uses the Fetch API to request the films from the SWAPI, reads the `results` array and adds one `li` per movie with its `title` to `#list_movies`.
- `7-main.html`: test page with an empty `ul` whose id is `list_movies`.

## 8. Say Hello!

- `8-script.js`: loaded in the `head`, it waits for `DOMContentLoaded`, fetches the translation from the hellosalut API and writes `hello` into `#hello` with `textContent`.
- `8-main.html`: test page that imports the script in the `head` and has an empty `div` with id `hello`.
