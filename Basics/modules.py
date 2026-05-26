
# EXTERNAL MODULES
from rich import print           # Rich module for styled terminal output
import pyjokes                   # Pyjokes module for random jokes

print("[bold green]--- Pyjokes Example ---[/bold green]")
for i in range(3):
    joke = pyjokes.get_joke()
    print(f"[yellow]{joke}[/yellow]")

print("\n[bold blue]Hello World with Rich Styling![/bold blue]")


# BUILT-IN MODULES
import sys                       # System-specific parameters
import math                      # Math operations
import random                    # Random number generation
import datetime                  # Date and time operations
import os                        # OS operations
import platform                  # System platform info

# Example usage
print("\n[bold green]--- Built-in Modules Example ---[/bold green]")

# sys module
print(f"Python Executable: {sys.executable}")

# math module
print(f"Square root of 16 is: {math.sqrt(16)}")

# random module
print(f"Random number between 1 and 10: {random.randint(1, 10)}")

# datetime module
now = datetime.datetime.now()
print(f"Current date and time: {now}")

# os module
print(f"Current working directory: {os.getcwd()}")

# platform module
print(f"System platform: {platform.system()} {platform.release()}")

import time

for i in range(5):
    print(f"\rLoading... {i}", end="")
    time.sleep(1)
