import json

def load_emails():
    with open("emails.json", "r", encoding="utf-8") as file:
        return json.load(file)
    
def remove_sender(emails, sender_name):
    removed = []
    remaining = []
    for email in emails:
        if sender_name.lower() in email["sender"].lower():
            removed.append(email)
        else:
            remaining.append(email)
    return remaining, removed

def save_filtered_emails(emails, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(emails, file, indent=4)