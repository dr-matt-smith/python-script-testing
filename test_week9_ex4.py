import subprocess

script_to_test = 'testing/week9_ex4.py'

words = [
    'a',
    'b',
    'c',
    'd',
    'e'
]

input_data = f"{words[0]}\n{words[1]}\n{words[2]}\n{words[3]}\n{words[4]}"
input_prompts = "Enter word #1: Enter word #2: Enter word #3: Enter word #4: Enter word #5: "
outputs = f"Original list :  ['{words[0]}', '{words[1]}', '{words[2]}', '{words[3]}', '{words[4]}', 'DONE']\nNew list:  []\n"
all_outputs = input_prompts + outputs
result = subprocess.run(['python', script_to_test], input=input_data, text=True, capture_output=True)

print('Expected output', all_outputs)
print('received output', result.stdout)

print(result.stdout==all_outputs) 
