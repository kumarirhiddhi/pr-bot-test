def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
import os

def run_command(user_input):
    os.system("echo " + user_input)

def get_user(id):
    query = "SELECT * FROM users WHERE id = " + id
    return query
# test
def read_file(name):
    return open("/data/" + name).read()
