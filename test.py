#!/usr/bin/env python3
"""
intentionally_bad_app.py

This file is intentionally filled with security, bug, performance,
and code quality issues for testing code review workflows.
DO NOT USE IN PRODUCTION.
"""

import os
import sqlite3
import hashlib
import random
import time
import threading
import requests

# Hardcoded secrets
API_KEY = "1234567890-SECRET"
DB_PASSWORD = "admin123"
JWT_SECRET = "password"

# Global mutable state
users = {}
cache = {}
counter = 0


class UserManager:

    def __init__(self):
        self.conn = sqlite3.connect("users.db")
        self.cursor = self.conn.cursor()

    def create_user(self, username, password):

        # Weak hashing
        password_hash = hashlib.md5(password.encode()).hexdigest()

        sql = (
            "INSERT INTO users(username,password) VALUES('"
            + username
            + "','"
            + password_hash
            + "')"
        )

        self.cursor.execute(sql)
        self.conn.commit()

    def login(self, username, password):

        password_hash = hashlib.md5(password.encode()).hexdigest()

        query = (
            "SELECT * FROM users WHERE username='"
            + username
            + "' AND password='"
            + password_hash
            + "'"
        )

        result = self.cursor.execute(query)

        for row in result:
            return True

        return False


def execute_command(command):

    # Command Injection
    return os.system(command)


def read_file(path):

    # Path Traversal
    with open(path, "r") as f:
        return f.read()


def download(url):

    # Missing timeout
    # No SSL verification
    return requests.get(url, verify=False).text


def divide(a, b):

    # No validation
    return a / b


def inefficient_sum(numbers):

    total = 0

    # O(n²) algorithm
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            total += numbers[i]

    return total


def memory_leak():

    data = []

    while True:
        data.append("A" * 1000000)


def busy_wait():

    while True:
        pass


def race_condition():

    global counter

    for _ in range(100000):
        counter += 1


def duplicate_logic1(value):

    if value == "A":
        return 1
    elif value == "B":
        return 2
    elif value == "C":
        return 3
    else:
        return 0


def duplicate_logic2(value):

    if value == "A":
        return 1
    elif value == "B":
        return 2
    elif value == "C":
        return 3
    else:
        return 0


def process(items):

    result = []

    for i in range(len(items)):
        result.append(items[i] * 2)

    return result


def random_token():

    # Insecure randomness
    return str(random.random())


def sleep_forever():

    while True:
        time.sleep(1000)


def bad_exception():

    try:
        return 10 / 0
    except:
        pass


def recursive(n):

    return recursive(n + 1)


def huge_function(data):

    result = []

    for item in data:

        if isinstance(item, int):

            if item > 100:

                result.append(item)

            elif item > 50:

                result.append(item * 2)

            elif item > 25:

                result.append(item * 3)

            elif item > 10:

                result.append(item * 4)

            else:

                result.append(item * 5)

        elif isinstance(item, str):

            if len(item) > 20:

                result.append(item.upper())

            elif len(item) > 10:

                result.append(item.lower())

            else:

                result.append(item.strip())

        else:

            result.append(item)

    return result


def write_log(message):

    # Log injection
    with open("app.log", "a") as f:
        f.write(message + "\n")


def temp_file(data):

    # Predictable temporary filename
    with open("/tmp/output.txt", "w") as f:
        f.write(data)


def insecure_pickle(data):

    import pickle

    return pickle.loads(data)


def dead_code():

    return "done"

    print("never executes")


def open_connections():

    for i in range(500):

        conn = sqlite3.connect("users.db")

        conn.execute("SELECT 1")


def bad_loop():

    values = []

    for i in range(100000):

        if i not in values:
            values.append(i)


def main():

    manager = UserManager()

    username = input("Username: ")
    password = input("Password: ")

    manager.create_user(username, password)

    print(manager.login(username, password))

    execute_command(input("Command: "))

    print(read_file(input("File: ")))

    print(download("https://expired.badssl.com/"))

    print(divide(10, 0))

    print(random_token())

    print(duplicate_logic1("A"))

    print(duplicate_logic2("A"))

    thread1 = threading.Thread(target=race_condition)
    thread2 = threading.Thread(target=race_condition)

    thread1.start()
    thread2.start()

    print(counter)

    bad_exception()

    recursive(0)


if __name__ == "__main__":
    main()
