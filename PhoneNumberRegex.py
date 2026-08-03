import pyperclip
import re
text = pyperclip.paste()
obj = re.compile(r'\(\d\d\d\)\s\d\d\d-\d\d\d\d')
list = re.findall(obj,text)
for x in list:
    print(x)

#(920)699-0497	 (417)567-9162	 (706) 650-6672	 (743) 998-4572	 (954) 838-9322	 (484) 221-7161	 (416) 627-6614	 (787) 161-8429	 (480) 729-6035	 (406) 976-7707	 (475) 212-4779	 (614) 635-0228	 (510) 431-3352	 (516) 749-8076
