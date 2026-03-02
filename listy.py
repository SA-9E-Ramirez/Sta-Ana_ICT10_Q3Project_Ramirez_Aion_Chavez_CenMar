from pyscript import document
import random

# Output element
output_div = document.getElementById("output")

# Small pools to compose random full names
first_names = ["Ava", "Ben", "Cora", "Dante", "Elise", "Finn", "Gina", "Hugo", "Ivy", "Jude", "Reyes", "Morgan", "Aion", "Technoblade", "Lewis", "Sam (not Samuel)", "Rosa", "Pablo", "Liam", "Olivia", "Noah", "Nolan", "William", "Estaban",]

def make_random_name():
    return f"{random.choice(first_names)}"

def generate_roster(count=5):
    # produce up to `count` unique names
    roster = set()
    max_unique = len(first_names)
    count = min(count, max_unique)
    while len(roster) < count:
        roster.add(make_random_name())
    return list(roster)

def show_random_roster(count=5):
    roster = generate_roster(count)
    html_content = "<ul class='list-group'>"
    for name in roster:
        html_content += f"<li class='list-group-item'>{name}</li>"
    html_content += "</ul>"
    output_div.innerHTML = html_content

# Run once on load with 4 names (adjust number as needed)
show_random_roster(10)