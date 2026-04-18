new_file = open('New_File.txt','x')
new_file.close()
import os
print("Checking if my_file exists or not...")
if os.path.exists('New_File.txt'):
    os.remove('New_File.txt')
else:
    print("The file does not exist")
my_file = open('my_file.txt','w')
my_file.write("This is my file")
my_file.close()
os.remove('my_file.txt')
os.rmdir('Folder')