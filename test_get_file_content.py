from functions.get_file_content import get_file_content


def run_test(working_directory, file_path):
    result = get_file_content(working_directory, file_path)
    print(f"result for '{file_path}':\n{result}")

if __name__ == "__main__":
    run_test(working_directory="calculator", file_path="lorem.txt")
    run_test(working_directory="calculator", file_path="main.py")
    run_test(working_directory="calculator", file_path="pkg/calculator.py")
    run_test(working_directory="calculator", file_path="/bin/cat")
    run_test(working_directory="calculator", file_path="pkg/does_not_exist.py")