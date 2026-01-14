marks = []

def add_mark():
    mark = int(input("Enter mark (0–100): "))
    if 0 <= mark <= 100:
        marks.append(mark)
        print("Mark added successfully.")
    else:
        print("Invalid mark. Try again.")

def show_marks():
    if len(marks) == 0:
        print("No marks entered yet.")
    else:
        print("Marks:", marks)

def show_average():
    if len(marks) == 0:
        print("No marks to calculate average.")
    else:
        average = sum(marks) / len(marks)
        print("Average mark:", round(average, 2))

def show_high_low():
    if len(marks) == 0:
        print("No marks available.")
    else:
        print("Highest mark:", max(marks))
        print("Lowest mark:", min(marks))

while True:
    print("\n--- Student Marks Manager ---")
    print("1. Add mark")
    print("2. Show all marks")
    print("3. Show average")
    print("4. Show highest & lowest")
    print("5. Exit")

    choice = input("Choose an option (1–5): ")

    if choice == "1":
        add_mark()
    elif choice == "2":
        show_marks()
    elif choice == "3":
        show_average()
    elif choice == "4":
        show_high_low()
    elif choice == "5":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
