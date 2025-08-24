# File Handling + Exception Handling Assignment

try:
    # Open file in write mode and add some content
    with open("students.txt", "w") as file:
        file.write("Akanni Oluwafemi - Data Analytics\n")
        file.write("John Doe - Software Engineering\n")
        file.write("Jane Smith - UI/UX Design\n")

    # Now open file in read mode
    with open("students.txt", "r") as file:
        print("📖 File Content:")
        print(file.read())

except FileNotFoundError:
    print("❌ Error: File not found.")
except PermissionError:
    print("❌ Error: You don’t have permission to access this file.")
except Exception as e:
    print("❌ Unexpected error:", e)
