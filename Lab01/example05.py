total_seconds = int(input("Enter video resolution in seconds: "))
minutes = total_seconds // 60
seconds = total_seconds % 60
print(f"Duration:{minutes} minutes and{seconds} seconds")