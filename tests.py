from functions.run_python import run_python_file


def test():
    # Test running main.py
    print("Testing calculator/main.py:")
    result = run_python_file("calculator", "main.py")
    print(result)
    print("\n" + "-" * 50 + "\n")

    # Test running tests.py
    print("Testing calculator/tests.py:")
    result = run_python_file("calculator", "tests.py")
    print(result)
    print("\n" + "-" * 50 + "\n")

    # Test running file outside working directory
    print("Testing ../main.py:")
    result = run_python_file("calculator", "../main.py")
    print(result)
    print("\n" + "-" * 50 + "\n")

    # Test running nonexistent file
    print("Testing nonexistent.py:")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)


if __name__ == "__main__":
    test()
