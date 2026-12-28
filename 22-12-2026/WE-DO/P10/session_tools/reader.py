import csv

def read_sessions(file_name):
    sessions = []
    with open(file_name, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            sessions.append(row)
    return sessions
