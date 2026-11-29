# Online Python compiler (interpreter)
# Write and run Python online using this editor.

name = input("What is your name? ")
hours = float(input("How many hours have you studied? "))
target = float (input("What is your weekly target? "))
remaining = max(target - hours, 0)
print(f"Hello,{name}!")
print(f"You studied {hours:.1f} hours.")
if hours>= target:
  print("You reached your target!")
else:
  print(f"You need {remaining:.1f} more hours.")
