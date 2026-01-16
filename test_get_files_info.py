from functions.get_files_info import get_files_info

def run_test(working_directory, directory):
    result = get_files_info(working_directory, directory)
    if directory == ".":
        print(f"result for current:\n{result}")
    else: 
        print(f"result for '{directory}':\n{result}")

if __name__ == "__main__":
    run_test(working_directory="calculator", directory=".")
    run_test(working_directory="calculator", directory="pkg")
    run_test(working_directory="calculator", directory="/bin")
    run_test(working_directory="calculator", directory="../")