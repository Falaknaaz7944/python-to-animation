from parser import parse_code
from executor import Executor
import json

code = """
total = 0
nums = [1,2,3]

for n in nums:
    total = total + n
"""

parsed = parse_code(code)
executor = Executor()
steps = executor.execute(parsed)

with open("steps.json", "w") as f:
    json.dump(steps, f, indent=2)

print("✅ Steps generated → steps.json")
