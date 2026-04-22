with open('ipl_analysis.py', 'r') as f:
    content = f.read()

content = content.replace("DATA_DIR    = 'data'", "DATA_DIR    = '.'")
content = content.replace("os.path.join(DATA_DIR    = '.', ", "os.path.join(DATA_DIR, ")

with open('ipl_analysis.py', 'w') as f:
    f.write(content)

print("Fixed!")