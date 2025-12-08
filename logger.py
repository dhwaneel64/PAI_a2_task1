from datetime import datetime

def log_action(message):
    #appends timestamp and add message to log file
    with open("user_log.txt", "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")


def read_log():
    #returns all lines from log file as a list
    try:
        with open("user_log.txt", "r") as f:
            return f.readlines()
    except FileNotFoundError:
        return []
