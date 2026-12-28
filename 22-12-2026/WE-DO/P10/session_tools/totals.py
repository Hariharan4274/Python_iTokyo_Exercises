def calculate_total(sessions):
    total = 0
    for session in sessions:
        total = total + int(session["registered"])
    return total
