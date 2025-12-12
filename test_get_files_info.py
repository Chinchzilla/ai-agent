from functions.get_files_info import get_files_info


def test_get_files_info():
    # Test directories have {"working_directory": [subdirectories]} format
    test_cases = {"calculator": [".", "pkg", "/bin", "../", "pkg"]}

    for work_dir, sub_dirs in test_cases.items():
        for sub_dir in sub_dirs:
            print(_get_current_dir_string(sub_dir))
            print(
                "\n".join(
                    [
                        "\t" + str
                        for str in get_files_info(work_dir, sub_dir).split("\n")
                    ]
                )
            )


def _get_current_dir_string(current_dir):
    dir_str = ""

    match current_dir.strip():
        case ".":
            dir_str = "current"
        case _:
            dir_str = '"' + f"{current_dir}" + '"'

    return f"Result for {dir_str} directory:"


if __name__ == "__main__":
    test_get_files_info()
