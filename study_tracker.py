# Online Python compiler (interpreter)
# Write and run Python online using this editor.


name = input("What is your name? ")

try:
    hours = float(input("How many hours have you studied? "))
    target = float(input("What is your weekly target? "))

except ValueError:
    print("Please enter numbers only.")

else:
    if hours < 0:
        print("Study hours cannot be negative.")

    elif target <= 0:
        print("Weekly target must be greater than 0.")

    else:
        remaining = max(target - hours, 0)
        percentage = (hours / target) * 100

        print(f"Percentage completed: {percentage:.1f}%")
        print(f"Hello, {name}!")
        print(f"You studied {hours:.1f} hours.")

        if hours > target:
            print("You exceeded your weekly target!")

        elif hours == target:
            print("You reached your weekly target!")

        else:
            print(f"You need {remaining:.1f} more hours.")

        with open("my_study_records.txt", "a") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Hours studied: {hours}\n")
            file.write(f"Weekly target: {target}\n")
            file.write("--------------------\n")

        print("Study record saved successfully!")

        print("\n--- SAVED STUDY RECORDS ---")

        with open("my_study_records.txt", "r") as file:
            print(file.read())
