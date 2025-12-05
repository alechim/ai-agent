from functions.get_files_info import get_files_info

def main():
    # Should return files from calculator directory
    print(f"Result for current directory:")
    print(get_files_info("calculator", "."))
    print()

    # Should return files from pkg directory
    print(f"Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # Should return an error (outside working directory)
    print(f"Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print()

    # Should return an error (outside working directory)
    print(f"Result for '../' directory:")
    print(get_files_info("calculator", "../"))
    print()


if __name__ == "__main__":
    main()