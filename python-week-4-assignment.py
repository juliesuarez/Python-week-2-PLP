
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

#Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
try:
    input_file = open('output.txt', 'r', encoding='utf-8')
    content = input_file.read()
    word_count = len(content.split())
    print(content)
except FileNotFoundError:
    print("The file 'output.txt' does not exist.Please create it first.")