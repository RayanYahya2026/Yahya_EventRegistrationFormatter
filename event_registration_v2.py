#Version 2: Added Student Event Registration String formatting
# Student Event Registration - Version 2

# Get student and event information
first_name = input("Enter first name: ").strip()
last_name = input("Enter last name: ").strip()
section = input("Enter section: ").strip()
event_name = input("Enter event name: ").strip()
year = input("Enter event year: ")
month = input("Enter event month: ")
day = input("Enter event day: ")

# Format the text
full_name = (first_name + " " + last_name).title()
name_code = full_name.upper()
formatted_section = section.upper()
formatted_event = event_name.title()

# Display the information
print("\nStudent Event Registration Summary")
print("Name:", full_name)
print("Name Code:", name_code)
print("Section:", formatted_section)
print("Event:", formatted_event)
print("Event Year:", year)
print("Event Month:", month)
print("Event Day:", day)
