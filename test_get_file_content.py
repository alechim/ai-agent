from functions.get_file_content import get_file_content

def main():
    # Should get content from main.py
    print(get_file_content("calculator", "main.py"))
    print()

    # Should get content from calculator.py
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    # Should return an error string
    print(get_file_content("calculator", "/bin/cat"))
    print()

    # Should return an error string
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()


if __name__ == "__main__":
    main()