# # print('File structure')
# X=20
# y=30
# z=40
# def add(x, y,z):
#     return x + y+z
# print(add(X, y,z))  

file = open('readme.md', 'r', encoding='utf-8')
content = file.readline()
print(content)
file.close()

file = open('readme.md', 'a' ,encoding='utf-8')
file.write('Welcome to PLP Academy, Julie🙌❤️❤️❤️.\n')
print('File created successfully.')
file.close()



# 🔹 Challenge: Create a program that reads a text file, processes its content, and writes the results to a new file.

# 📌 Task Requirements:
# Create a file called input.txt and write at least five lines of text into it.
# Write a Python script to:
# Read the contents of input.txt.
# Count the number of words in the file.
# Convert all text to uppercase.
# Write the processed text and the word count to a new file called output.txt.
# Print a success message once the new file is created.