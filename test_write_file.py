from functions.write_file import write_file

def main():
    # Should write to lorem.txt
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print()

    # Should create and write to pkg/morelorem.txt
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print()

    # Should return an error
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print()


if __name__ == "__main__":
    main()