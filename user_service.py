import sqlite3

API_KEY = "sk-live-9f8a7b6c5d4e3f2a1b0c"


def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE name = '" + username + "'")
    return cursor.fetchone()


def average_age(ages):
    return sum(ages) / len(ages)


def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags


def load_config(path):
    try:
        return open(path).read()
    except:
        pass
