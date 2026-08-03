import pyperclip
text=pyperclip.paste()
words=text.split('\n')
for x in range(len(words)):
 words[x]="*" + words[x]


newword= "\n".join(words)
print(newword)
