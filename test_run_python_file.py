from functions.run_python_file import run_python_file

def run_test(working_directory, file_path, args=None):
    result = run_python_file(working_directory, file_path, args)
    print(f"result for running '{file_path}' with args {args}:\n{result}")

if __name__ == "__main__":
    run_test(working_directory="calculator", file_path="main.py")
    run_test(working_directory="calculator", file_path="main.py", args=["3 + 5"])
    run_test(working_directory="calculator", file_path="tests.py")
    run_test(working_directory="calculator", file_path="../main.py")
    run_test(working_directory="calculator", file_path="nonexistent.py")
    run_test(working_directory="calculator", file_path="lorem.txt")