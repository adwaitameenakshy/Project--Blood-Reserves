import mysql.connector

from modules.config import DB_CONFIG


def get_connection():

    return mysql.connector.connect(

        host=DB_CONFIG["host"],

        user=DB_CONFIG["user"],

        password=DB_CONFIG["password"],

        database=DB_CONFIG["database"],

        charset=DB_CONFIG["charset"]

    )


def execute_query(
        query,
        values=None
):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        if values:

            cursor.execute(
                query,
                values
            )

        else:

            cursor.execute(
                query
            )

        conn.commit()

        return cursor.rowcount

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()

        if conn.is_connected():

            conn.close()


def fetch_all(
        query,
        values=None
):

    conn = get_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    try:

        if values:

            cursor.execute(
                query,
                values
            )

        else:

            cursor.execute(
                query
            )

        return cursor.fetchall()

    finally:

        cursor.close()

        if conn.is_connected():

            conn.close()


def fetch_one(
        query,
        values=None
):

    conn = get_connection()

    cursor = conn.cursor(
        dictionary=True
    )

    try:

        if values:

            cursor.execute(
                query,
                values
            )

        else:

            cursor.execute(
                query
            )

        return cursor.fetchone()

    finally:

        cursor.close()

        if conn.is_connected():

            conn.close()
