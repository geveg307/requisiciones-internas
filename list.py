import os
os.chdir(r'c:\Users\papay\Documents\Proyectos-Miguel-V')
files = []
for dp, dn, filenames in os.walk('.'):
    for f in filenames:
        if '.git' not in dp and 'node_modules' not in dp and f != 'list.py' and f != 'file_list.txt':
            files.append(os.path.abspath(os.path.join(dp, f)))
print("FILES:", files)
with open(r'c:\Users\papay\Documents\Proyectos-Miguel-V\file_list.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(files))

