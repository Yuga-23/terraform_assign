import re

sample="I'm practicing python in vscode"
pattern=r'python'

sample = re.search(pattern,sample)
if sample:
    print("pattern found",sample.group())
else:
    print("pattern not found")