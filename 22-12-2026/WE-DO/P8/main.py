from library_tools import loans
from library_tools import members

print("Student loan days:", loans.loan_days("student"))
print("Staff loan days:", loans.loan_days("staff"))
print(members.member_label("M101", "Ravi"))
