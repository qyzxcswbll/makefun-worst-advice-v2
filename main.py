import os
line = "I followed 'buy the dip' with my rent money; the dip kept dipping, and my landlord refused to accept crypto."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
