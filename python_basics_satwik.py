name=str(input("Enter your name:"))
age=int(input("Enter your age:"))
height=float(input("Enter your height in meters:"))
student=bool(input("Are you a student(True/False):"))

print("Name:",name,"Age:",age,"Height:",height,"Student:",student)

print(f"Name:{name},Age:{age},Height:{height},Student:{student}")

print("Age in months:",age*12)

print("Age in days:",age*365)

print("Remainder when age is divided by 7:",age%7)

print("Age raised to the power of 2:",age**2)