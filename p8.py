filename = "example.txt"
with open(filename, "a+") as f:
	# Move cursor to start to read existing content
	f.seek(0)
	content = f.read()
	if content:
		print("Existing content:\n", content)
	else:
		print("File is empty or newly created.")

	f.write("This line is added to the file.\n")

	f.seek(0)
	print("\nUpdated file content:\n", f.read())