from agent import debug_code

buggy_code = """
numbers = [1, 2, 3, 4, 5]

for i in range(len(numbers) + 1):
    print(numbers[i])
"""

result = debug_code(buggy_code)

print(result)