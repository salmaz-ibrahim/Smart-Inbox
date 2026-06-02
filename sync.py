from gmail_service import trash_email


def sync_inbox(
    service,
    original_emails,
    remaining_emails
):

    original_ids = {
        email["id"]
        for email in original_emails
    }

    remaining_ids = {
        email["id"]
        for email in remaining_emails
    }

    removed_ids = (
        original_ids -
        remaining_ids
    )

    print(
        f"\nFound {len(removed_ids)} emails to remove."
    )

    for message_id in removed_ids:

        trash_email(
            service,
            message_id
        )

    print(
        f"Moved {len(removed_ids)} emails to trash."
    )