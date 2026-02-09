# Program to remove lines starting with any pre-fix

file1 = open('Codingal.txt','r')
file2 = open('Codingal.txt','w')

# reading each line from orginal file
# text file
for line in file1.readlines():

      # reading all lines that
      # do not begin with "Coding"
    if not (line.startswith ('Coding')):
      
      # printing those lines
      (line)

      # storing only these lines that
      # do not begin with "Coding"
      file2.write(line)

# close and save the files
file2.close()
file1.close()