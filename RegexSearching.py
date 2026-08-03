import re
import os
os.chdir("FirstProjects\\regex")
s =input("Write a text to be searched: ")
for file in os.listdir():
    if file.endswith(".txt"):
        x = open(file,'r')
        text = x.read()
        pattern = re.compile(s)
        obj = pattern.search(text)
        print(obj.group())
