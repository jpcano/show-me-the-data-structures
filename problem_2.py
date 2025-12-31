import os

def find_files(suffix: str, path: str) -> list[str]:
    """
    Find all files beneath path with file name suffix.

    Note that a path may contain further subdirectories
    and those subdirectories may also contain further subdirectories.

    There are no limit to the depth of the subdirectories can be.

    Parameters:
    -----------
    suffix : str
        The suffix of the files to be found.
    path : str
        The root directory path where the search should begin.

    Returns:
    --------
    list[str]
        A list of file paths that end with the given suffix.
    """
    if not os.path.isdir(path):
        return []
    ret: list[str] = []
    for f in os.listdir(path):
        filepath = os.path.join(path, f)
        if os.path.isfile(filepath):
            if filepath.endswith(suffix):
                ret.append(filepath)
        else:
            ret += find_files(suffix, filepath)
    return ret


if __name__ == "__main__":
    ###########################################################################
    # Test Case 1: Standard test case with known structure
    ###########################################################################
    print("Test Case 1: Standard directory structure")
    expected_c_files = [
        './testdir/subdir1/a.c', 
        './testdir/subdir3/subsubdir1/b.c', 
        './testdir/subdir5/a.c', 
        './testdir/t1.c'
        ]
    
    result1 = find_files(".c", "./testdir")
    assert sorted(result1) == sorted(expected_c_files)

    ###########################################################################
    # Test Case 2: Non esistent path or extension
    ###########################################################################
    print("Test Case 2: Non esistent path or extension")
    result = find_files(".c", "./nonexistentpath")
    assert result == []

    result = find_files(".nonesistentextension", "./testdir")
    assert result == []

    ###########################################################################
    # Test Case 3: Edge cases in the path specification
    ##########################################################################
    print("Test Case 3: Edge cases in the path specification")
    
    # The testdir is specified without the relative path "./"
    result = find_files(".c", "testdir")
    sorted(result) == sorted(expected_c_files)

    # The extension is specified without the dot "."
    result = find_files("c", "testdir")
    sorted(result) == sorted(expected_c_files)
    