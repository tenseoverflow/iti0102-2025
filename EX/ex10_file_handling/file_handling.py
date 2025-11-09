"""File handling."""

import csv


def mesh_two_lists_to_csv_file(list1: list, list2: list, filename: str):
    """
    Merge two lists together into a CSV file, where the first elements of the lists are on the first line, the second elements on the second line and so on.

    Both lists have the same number of elements.
    """
    combined = zip(list1, list2)

    with open(filename, "w", newline="") as f:
        csv_writer = csv.writer(f)
        csv_writer.writerows(combined)


def replace_vowels_in_file(input_file: str, output_file: str):
    """
    Replace all vowels in the text with an asterisk (*).

    This function finds all vowels (AEIOUaeiou) in the input file text, replaces them with an asterisk (*) and writes the result to the output file.
    """
    from re import sub

    with open(input_file, "r") as f:
        readed = f.readlines()

    with open(output_file, "w") as o:
        for i in readed:
            substituted = sub(r"[AEIOUaeiou]", "*", i)
            o.write(substituted)


def reverse_rows_in_csv_file(input_file: str, output_file: str):
    """
    Reverse the order of rows in a CSV file.

    This function reads the contents of an input CSV file and writes it to an
    output CSV file with the rows in reversed order.
    """
    with open(input_file, "r") as f:
        csv_reader = list(csv.reader(f, delimiter=","))

    with open(output_file, "w") as o:
        csv_writer = csv.writer(o, delimiter=",")
        for i in csv_reader[::-1]:
            csv_writer.writerow(i)


def swap_header_and_data_in_csv_file(header: list, data: list):
    """
    Swap the header row with a data row in a CSV file.

    This function takes a header row and a data row, swaps their positions,
    and writes them to a CSV file. If the data row is longer, it pads the header
    row with empty strings to match the length.
    The output should be written into "swapped_file.csv" file.
    """
    with open("swapped_file.csv", "w") as f:
        csv_reader = csv.writer(f, delimiter=",")

        header = [i for i in header if i != ""]
        data = [i for i in data if i != ""]

        if len(header) < len(data):
            csv_reader.writerow(data)
            csv_reader.writerow(header)
        else:
            csv_reader.writerow(header)
            csv_reader.writerow(data)


if __name__ == "__main__":
    mesh_two_lists_to_csv_file(
        ["data1", "data2"], ["data3", "data4"], "mesh_two_lists_to_csv_file.csv"
    )

    with open("mesh_two_lists_to_csv_file.csv", "r") as file:
        reader = csv.reader(file)
        output = [row for row in reader]
        for row in output:
            print(",".join(row))
    # data1,data3
    # data2,data4
    print("\n")

    with open("replace_vowels_in_file_input.txt", "w") as file:
        file.write("Hello World")

    replace_vowels_in_file(
        "replace_vowels_in_file_input.txt", "replace_vowels_in_file_output.txt"
    )

    with open("replace_vowels_in_file_output.txt", "r") as file:
        print(file.read() + "\n")
    # "H*ll* W*rld"

    with open("reverse_rows_in_csv_file_input.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["1", "2", "3"])
        writer.writerow(["4", "5", "6"])

    reverse_rows_in_csv_file(
        "reverse_rows_in_csv_file_input.csv", "reverse_rows_in_csv_file_output.csv"
    )
    with open("reverse_rows_in_csv_file_output.csv", "r") as file:
        print(file.read())
    # 4,5,6
    # 1,2,3

    swap_header_and_data_in_csv_file(["A", "B", "C"], [1, 2, 3, 4])
    with open("swapped_file.csv", "r") as file:
        print(file.read())
    # 1,2,3,4
    # A,B,C,
    import os

    os.remove("mesh_two_lists_to_csv_file.csv")
    os.remove("replace_vowels_in_file_input.txt")
    os.remove("replace_vowels_in_file_output.txt")
    os.remove("reverse_rows_in_csv_file_input.csv")
    os.remove("reverse_rows_in_csv_file_output.csv")
    os.remove("swapped_file.csv")
