import json
import os

SESSION_FILE = "session.json"


def save_session(
        user_type,
        user_id
):

    data = {

        "user_type": user_type,

        "user_id": user_id

    }

    with open(

        SESSION_FILE,

        "w",

        encoding="utf-8"

    ) as file:

        json.dump(

            data,

            file

        )


def load_session():

    if not os.path.exists(
        SESSION_FILE
    ):

        return None

    try:

        with open(

            SESSION_FILE,

            "r",

            encoding="utf-8"

        ) as file:

            return json.load(
                file
            )

    except Exception:

        return None


def clear_session():

    if os.path.exists(
        SESSION_FILE
    ):

        os.remove(
            SESSION_FILE
        )