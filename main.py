from urllib import request

from gmail_service import get_gmail_service, trash_email
import json
from email_filter import load_emails, save_filtered_emails, remove_sender
from sync import sync_inbox
from ai_helper import interpret_user_request


def main():
    emails = []

    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        maxResults=100
    ).execute()

    messages = results.get("messages", [])

    for message in messages:

        msg = service.users().messages().get(
            userId="me",
            id=message["id"]
        ).execute()

        headers = msg["payload"]["headers"]

        subject = "No Subject"
        sender = "Unknown"

        for header in headers:

            if header["name"] == "Subject":
                subject = header["value"]

            if header["name"] == "From":
                sender = header["value"]

        snippet = msg.get("snippet", "")
        emails.append({
            "id": message["id"],
            "sender": sender,
            "subject": subject,
            "snippet": snippet
        })
    
    #Save it as JSON file
    with open("emails.json", "w", encoding="utf-8") as file:
        json.dump(emails, file, indent=4)
    
    #original_emails = load_emails("emails.json")
    
    
    emails = load_emails()
    senders = set()

    for email in emails:
        senders.add(email["sender"])
    
    print("\nUnique senders:\n")
    for sender in sorted(senders):
        print(sender)

    user_input = input("\nWhat would you like me to do?\n")
    request = interpret_user_request(user_input)
    if not request:
        print("Sorry, I couldn't understand your request.")
        return
    
    sender_name = request["sender"]
    print(f"\nAI identified sender: {sender_name}")

    remaining_emails, removed_emails = remove_sender(emails, sender_name)

    if len(removed_emails) == 0:
        print(
            f"\nNo emails found matching '{sender_name}'."
        )
        return

    save_filtered_emails(remaining_emails, "remaining_emails.json")
    save_filtered_emails(removed_emails, "removed_emails.json")

    #updated_emails = load_emails("remaining_emails.json")

    print("\n Emails to be deleted:\n ")
    for email in removed_emails:
        print(f"{email['sender']} - {email['subject']}")
    confirm = input("\nType DELETE to continue: ")

    if confirm == "DELETE":
        success_count = 0
        for email in removed_emails:
            try:
                trash_email(service, email["id"])
                print(f"Trashed email with subject '{email['subject']}'")
                success_count += 1
            except Exception as e:
                print(f"Error occurred while trashing email with subject '{email['subject']}': {e}")

        print(f"\nMoved {len(removed_emails)} emails to Trash.")

    with open("remaining_emails.json", "r", encoding="utf-8") as file:
        json_content = file.read()
    

if __name__ == "__main__":
    main()