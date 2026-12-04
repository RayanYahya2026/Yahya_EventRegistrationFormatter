#Version 3: Added Student Event Registration Date formatting
# Student Event Registration - Version 3

import datetime

# Get student information
first_name = input("Enter first name: ").strip()
last_name = input("Enter last name: ").strip()
section = input("Enter section: ").strip()
event_name = input("Enter event name: ").strip()

# Get event date
year = int(input("Enter event year: "))
month = int(input("Enter event month: "))
day = int(input("Enter event day: "))

# Format student information
full_name = (first_name + " " + last_name).title()
name_code = full_name.upper()
formatted_section = section.upper()
formatted_event = event_name.title()

# Format event date
event_date = datetime.date(year, month, day)
formatted_date = event_date.strftime("%B %d, %Y")

# Display registration summary
print("\nStudent Event Registration Summary")
print()
print("Name:", full_name)
print("Name Code:", name_code)
print("Section:", formatted_section)
print("Event:", formatted_event)
print("Event Date:", formatted_date)
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")
print("Date/Time Feature Used: datetime")

print()
print("Registration record created successfully.")
