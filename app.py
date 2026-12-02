import subprocess

def greet_user(name):
    print("Hello, " + name)

def run_command(user_input):
    subprocess.call(user_input, shell=True)

greet_user("Adithyan")
