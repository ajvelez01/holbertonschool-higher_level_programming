#!/usr/bin/python3


def generate_invitations(template, attendees):
    """Generate invitation files from a template and a list of attendees."""
    if not isinstance(template, str):
        print("Invalid input type: template must be a string")
        return
    if not isinstance(attendees, list) or not all(
            isinstance(item, dict) for item in attendees):
        print("Invalid input type: attendees must be a list of dictionaries")
        return
    if template == "":
        print("Template is empty, no output files generated.")
        return
    if len(attendees) == 0:
        print("No data provided, no output files generated.")
        return

    keys = ["name", "event_title", "event_date", "event_location"]
    for index, attendee in enumerate(attendees, start=1):
        content = template
        for key in keys:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            content = content.replace("{" + key + "}", str(value))
        filename = "output_{}.txt".format(index)
        try:
            with open(filename, "w", encoding="utf-8") as output_file:
                output_file.write(content)
        except IOError as error:
            print("Error writing {}: {}".format(filename, error))
