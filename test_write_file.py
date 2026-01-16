from functions.write_file import write_file

def run_test(working_directory, file_path, content):
    result = write_file(working_directory, file_path, content)
    print(f"result for writing to '{file_path}':\n{result}")


if __name__ == "__main__":
    run_test(working_directory="calculator", file_path="lorem.txt", content="wait, this isn't lorem ipsum")
    run_test(working_directory="calculator", file_path="pkg/morelorem.txt", content="lorem ipsum dolor sit amet")
    run_test(working_directory="calculator", file_path="/tmp/temp.txt", content="this should not be allowed")
    run_test(working_directory="calculator", file_path="pkg/pkg/pkg/pkg/hellodownthere.txt", content="i say i say hello down there")