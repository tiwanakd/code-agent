from functions.get_files_info import get_files_info


def test() -> None:

    print(f"Results for current directory:")
    print(get_files_info("calculator", "."))
    print()

    print(f"Results for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    print(f"Results for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print()

    print(f"Results for '../' directory:")
    print(get_files_info("calculator", "../"))


if __name__ == "__main__":
    test()
