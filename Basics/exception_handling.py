# --- Taking integer input safely ---
try:
    a = int(input("Enter your input: "))
    print(a)
except ValueError:   # only catch what you expect
    print("Please enter a valid number.")
else:
    print("Nice! Input worked perfectly.")

# --- Division part (fixed logic) ---
try:
    a = int(input("Enter your dividend: "))
    b = int(input("Enter your divisor: "))

    if b == 0:   # actual zero check (not a/b == 0)
        raise ZeroDivisionError("You cannot divide by zero.")

    print("Result:", a / b)

except ValueError:
    print("Numbers only please.")
except ZeroDivisionError as e:
    print(e)

# --- Function to show try-except-finally behavior ---
def func():
    try:
        a = int(input("Enter your input here: "))
        print("You entered:", a)
        
        return   # function exits here, but wait...

    except ValueError:
        print("That was not a number.")
        return

    finally:
        # This part ALWAYS runs, even if return happens above
        print("This line always runs, no matter what.")

func()

# --- Manual indexing (without enumerate) ---
l = [1, 2, 3, 4, 5]

index = 0
for item in l:
    print(f"Item is {item} at index {index}")
    index += 1

print("---- Now using enumerate (cleaner way) ----")

# --- Using enumerate (better & Pythonic way) ---
for index, item in enumerate(l):
    print(f"Item is {item} at index {index}")
