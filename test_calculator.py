# adapted from:
# https://medium.com/@ianchau379/testing-functions-with-standard-input-and-output-5377299ae8d5

import subprocess
import equaliselib

script_to_test = 'calculator.py'


newline = '\n'
prompts_lines = []
inputs_lines = [
    '1',
    '2',
    '-'
]
outputs_lines = [
    '-1.00z'
]

prompts_string = newline.join(prompts_lines)
inputs_string  = newline.join(inputs_lines)
outputs_string = prompts_string + newline.join(outputs_lines) + newline
# print(f"prompts_string='{prompts_string}'")
# print(f"inputs_string='{inputs_string}'")
# print(f"outputs_string='{outputs_string}'")

result = subprocess.run(['python', script_to_test], input=inputs_string, text=True, capture_output=True)
assertion_success = result.stdout==outputs_string

expected_output = outputs_string.replace(newline, "\\n")
actual_output = result.stdout.replace(newline, "\\n")

expected_output = outputs_string
actual_output = result.stdout


print(f"Expected output string = \"{expected_output}\"")
print(f"Actual output string   = \"{actual_output}\"")

if assertion_success:
    print("SUCCESS - actual output exactly matches expected output")
else:
    print("FAIL: there were differences between expected and actual output")
    # s1, s2 = equaliselib.equalize_strings(expected_output, actual_output)

    # s1 = equaliselib.remove_spaces(expected_output)
    # s2 = equaliselib.remove_spaces(actual_output)
    # s3, s4 = equaliselib.equalize_strings(s1, s2)
    # s5 = s3.replace(" ", "")
    # s6 = s4.replace(" ", "")

    # print(s1)
    # print(s2)

    s1 = equaliselib.remove_spaces(expected_output)
    s2 = equaliselib.remove_spaces(actual_output)

    s1, s2 = equaliselib.equalize_strings(s1, s2)
    s1 = s1.replace(" ", "")
    s2 = s2.replace(" ", "")



    # s1 = s1.replace('_', "\U0001f6ab")
    # s2 = s2.replace('_', "\U0001f6ab")

    # BLACK RECTANGLE
    BLACK_RECT = "\U00002588"
    RED_CROSS = "\U0000274C"
    RED_EXCLAMATION = "\U00002757"
    MAH_JONG = "\U0001F004"
    BLACK_CIRCLE = "\U000025CF"
    SPIKE_CIRCLE = "\U00002739"
    DARK_SHADE = "\U00002593"
    s2 = s2.replace('_', DARK_SHADE)

    print(s1)
    print(s2)

