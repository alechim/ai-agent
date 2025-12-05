from functions.run_python_file import run_python_file

def main():
    # Should print the calculator's usage instructions
    print(run_python_file("calculator", "main.py"))
    print()
    
    # Should run calculator with a nasty rendered result
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()
    
    # Should run the calculator's tests successfully
    print(run_python_file("calculator", "tests.py"))
    print()
    
    # Should return an error
    print(run_python_file("calculator", "../main.py"))
    print()

    # Should return an error
    print(run_python_file("calculator", "nonexistent.py"))
    print()
    
    # Should return an error
    print(run_python_file("calculator", "lorem.txt"))
    print()


if __name__ == "__main__":
    main()