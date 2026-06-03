try:
file_name = "data.txt" 
file = open(file_name, "w") 
file.write("Hello, World!") 
except IOError: 
print("An error occurred while writing to the file!") 
else: 
print("Data successfully written to the file.")
try: 
file_name = "data.txt"
 file = open(file_name, "a") 
file.write("\nAppending additional content.") 
except IOError: 
print("An error occurred while appending to the file!") 
else: 
print("Data successfully appended to the file.")
finally: 
file.close() 
print("File closed.") 