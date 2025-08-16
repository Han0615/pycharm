import os

param = 'sound'

for (path, dir, files) in os.walk(param):
    for filename in files:
        ext = os.path.splitext(filename)[-1]
        if ext == '.txt':
            print(os.path.join(path, filename))