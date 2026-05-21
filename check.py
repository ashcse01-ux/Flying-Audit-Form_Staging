import re

with open('script.js', 'r') as f:
    text = f.read()

lines = text.split('\n')
in_backticks = False
for i, line in enumerate(lines):
    backticks = len(re.findall(r'(?<!\\)`', line))
    if backticks % 2 != 0:
        in_backticks = not in_backticks
        print(f"Line {i+1}: {line}")

