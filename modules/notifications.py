from database import execute_query, fetch_query

def create_notification(user_id, message):
    query = """
    INSERT INTO notifications (user_id, message, status)
    VALUES (%s, %s, 'pending')
    """
    execute_query(query, (user_id, message))


def get_notifications(user_id):
    return fetch_query(
        "SELECT * FROM notifications WHERE user_id=%s ORDER BY id DESC",
        (user_id,)
    )


def mark_as_sent(notification_id):
    execute_query(
        "UPDATE notifications SET status='sent' WHERE id=%s",
        (notification_id,)
    )
