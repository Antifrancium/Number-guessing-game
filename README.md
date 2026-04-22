# Random Number Generator
​This is a small Python project I built while learning how to handle user input and errors. I got tired of scripts crashing whenever I typed a letter by mistake, so I focused on making this one "crash-proof."
# What it does?
​ It asks you for a low number and a high number, then gives you a random one in between. It stays open in a loop so you can keep using it without restarting the script every time.
# Why I made it this way?
**It doesn't crash**: I used while loops and try/except blocks. If you enter "hello" instead of "5," it just tells you to try again instead of breaking.
​**Range Check**: Added a check to make sure the "Max" number is actually bigger than the "Min."
**​Clean Exit**: You can exit the loop whenever you're done.
​**How to use**:
​ Just run python generator.py and follow the prompts in the terminal.