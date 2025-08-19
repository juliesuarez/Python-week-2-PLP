
# # Create input.txt and write five lines of text
input_file = open('input.txt', 'w', encoding='utf-8')
input_file.write("This is the first line.\n")
input_file.write("Here is the second line.\n")
input_file.write("This is the third line.\n")
input_file.write("Fourth line is here.\n")
input_file.write("Finally, this is the fifth line.\n")
input_file.close()

# # append the existing code to read input.txt, process it, and write to output.txt
input_file = open('input.txt', 'r', encoding='utf-8')
content = input_file.read() 
word_count = len(content.split())
print(content)

# # add a new line to input.txt
input_file = open('input.txt', 'a', encoding='utf-8')
input_file.write("This is an additional line.\n")
print('File input.txt updated successfully.')
print(f'Word count: {word_count}')
input_file.close()

# handle exceptions while reading input.txt-try to rename the file to input1.txt and run the code below while the one above is commented out
try:
    input_file = open('input.txt', 'r', encoding='utf-8')
    content = input_file.read()
    word_count = len(content.split())
    print(f'Content of input.txt:\n{content}')
    input_file.close()
except FileNotFoundError:
    print("The file input.txt does not exist. Please create it first.")
