from functions.run_python_file import run_python_file

print("Usage")
print(run_python_file("calculator", "main.py"))

print("3+5")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("run tests")
print(run_python_file("calculator", "tests.py"))

print("Error runs:")
print(run_python_file("calculator", "../main.py"))
print(run_python_file("calculator", "nonexistent.py"))
print(run_python_file("calculator", "lorem.txt"))
