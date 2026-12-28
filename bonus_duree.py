duration = int(input("Duration in seconds: "))

hours = duration // 3600
remaining = duration % 3600

minutes = remaining // 60
seconds = remaining % 60

print(f"{hours} hour {minutes:00d} minutes {seconds:00d} seconds")