try :

 filename = input("Enter a filename to read: ")
 with open(filename, "r") as user_file:
    data = user_file.read()
    print("Here is your file content:")
    print(data)
except FileNotFoundError:
    print("Error: That file does not exist.")
except PermissionError:
    print("Error: You don't have permission to read that file.")
except Exception as e:
    print("Something went wrong:", e)
