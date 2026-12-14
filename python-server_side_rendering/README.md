# python-server_side_rendering

## 0. Creating a Simple Templating Program

- `task_00_intro.py`: `generate_invitations(template, attendees)` validates its inputs, replaces `{name}`, `{event_title}`, `{event_date}` and `{event_location}` with each attendee's values (or "N/A" when missing), and writes one `output_X.txt` file per attendee.

## 1. Creating a Basic HTML Template in Flask

- `task_01_jinja.py`: Flask app with routes `/`, `/about` and `/contact`, each rendering a template with `render_template`.
- `templates/header.html` and `templates/footer.html`: shared components with the navigation links (Home, About, Contact) and the copyright footer, included with `{% include %}`.
- `templates/index.html`, `templates/about.html` and `templates/contact.html`: pages that include the header and footer, with their own `h1` and paragraph.
