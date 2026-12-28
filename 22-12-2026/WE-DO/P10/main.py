from session_tools import reader
from session_tools import totals

sessions = reader.read_sessions("sessions.csv")
print("Sessions:", sessions)
print("Total registrations:", totals.calculate_total(sessions))

empty_sessions = reader.read_sessions("header_only.csv")
print("Header-only total:", totals.calculate_total(empty_sessions))
