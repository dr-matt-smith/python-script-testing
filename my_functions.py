# from:
# https://www.educative.io/answers/how-to-return-the-difference-of-two-strings-in-python
# and
# https://www.geeksforgeeks.org/python/print-colors-python-terminal/

from colorama import Fore

def difference(string1, string2):
    # split into words - space as separator
    # string1_list = string1.split()
    # string2_list = string2.split()

    # split into list of characters
    string1_list = list(string1)
    string2_list = list(string2)

    string1_set = set(string1_list) 
    string2_set = set(string2_list)

    string_diff_set = string1_set.symmetric_difference(string2_set)
    string_diff_string = ''.join(string_diff_set)
    isEmpty = (len(string_diff_set) == 0)

    return(string_diff_string)
