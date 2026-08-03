import pyperclip
import re
text = pyperclip.paste()
obj = re.compile(r'''[A-Za-z0-9_.*&%$#]+@gmail\.com''',re.VERBOSE)
print(obj.findall(text))
