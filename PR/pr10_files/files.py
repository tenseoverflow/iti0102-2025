"""Learn how to read from files and write to files."""

import csv


def count_row_number(name: str) -> int:
    """Count the number of lines in a file."""
    with open(name, "r") as f:
        leng = len(f.readlines())

    return leng


def find_last_row(name: str) -> str:
    """Find the last row of the file."""
    with open(name, "r") as f:
        last = f.readlines()

    return last[-1]


def append_to_file(file_name: str, message: str):
    """
    Write a message to a file.

    The file keeps all of its old content.
    If the file doesn't exist yet, create it.
    """
    with open(file_name, "a") as f:
        f.write(message)


def read_csv_file(name: str):
    """
    Read the contents of a CSV file and print each row as a list of values.

    Each value in a row is seperated by a coma (,).
    """
    with open(name, "r", newline="") as f:
        csv_reader = csv.reader(f, delimiter=",")

        for row in csv_reader:
            print(row)


def write_list_to_file(file_name: str, ls: list):
    """
    Write each element of a list to a file.

    Each element should be on a new line.
    """
    with open(file_name, "w") as f:
        for i in ls:
            f.write(i)

            if i != ls[-1]:
                f.write("\n")


def copy_file(source_filename: str, target_filename: str):
    """Copy the contents of the source file into the target file."""
    with open(source_filename, "r") as source:
        content = source.readlines()

    with open(target_filename, "w") as target:
        target.writelines(content)


def copy_csv_file(source_filename: str, target_filename: str):
    """Copy the contents of the source CSV file into the target CSV file."""
    with open(source_filename, "r") as source:
        csv_reader = list(csv.reader(source, delimiter=","))

    with open(target_filename, "w") as target:
        csv_writer = csv.writer(target, delimiter=",")
        for i in csv_reader:
            csv_writer.writerow(i)


if __name__ == "__main__":
    with open("test_file.txt", "w") as f:
        f.write("Line 1\nLine 2\nLine 3")

    with open("test_csv.csv", "w") as f:
        f.write("Name,Age,City\nAlice,25,New York\nBob,30,London")

    print("=== Testing count_row_number ===")
    print("Expected: 3")
    print("Actual:", count_row_number("test_file.txt"))
    print()

    print("=== Testing find_last_row ===")
    print("Expected: 'Line 3'")
    print("Actual:", repr(find_last_row("test_file.txt")))
    print()

    print("=== Testing append_to_file ===")
    append_to_file("test_file.txt", "\nLine 4")
    print("Appended 'Line 4' to test_file.txt")
    print("Last line should now be 'Line 4':", repr(find_last_row("test_file.txt")))
    print()

    print("=== Testing read_csv_file ===")
    print("Expected output:")
    print("['Name', 'Age', 'City']")
    print("['Alice', '25', 'New York']")
    print("['Bob', '30', 'London']")
    print("Actual output:")
    read_csv_file("test_csv.csv")
    print()

    print("=== Testing write_list_to_file ===")
    test_list = ["Item1", "Item2", "Item3"]
    write_list_to_file("list_output.txt", test_list)
    print("Created list_output.txt with items on separate lines")
    print("File contents:")
    with open("list_output.txt") as f:
        print(f.read())
    print()

    print("=== Testing copy_file ===")
    copy_file("test_file.txt", "copied_file.txt")
    print("Copied test_file.txt to copied_file.txt")
    print("Last line of copy:", repr(find_last_row("copied_file.txt")))
    print()

    print("=== Testing copy_csv_file ===")
    copy_csv_file("test_csv.csv", "copied_csv.csv")
    print("Copied test_csv.csv to copied_csv.csv")
    print("Contents of copied CSV:")
    read_csv_file("copied_csv.csv")
    print()

    # Clean up test files
    import os

    for f in [
        "test_file.txt",
        "test_csv.csv",
        "list_output.txt",
        "copied_file.txt",
        "copied_csv.csv",
    ]:
        try:
            os.remove(f)
        except FileNotFoundError:
            pass
