from reports import sales as sales_report
from reports import attendance as attendance_report

sales = [100, 200, 150]
attendance = ["A01", "A02", "A03", "A04"]
print("Sales total:", sales_report.summary(sales))
print("Attendance count:", attendance_report.summary(attendance))
