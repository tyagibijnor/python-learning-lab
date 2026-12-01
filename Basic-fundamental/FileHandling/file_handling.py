from pathlib import Path

from config import DATA_ROOT

file_path = DATA_ROOT / "example.csv"

FILE_PATH="sample.txt"

fh = open(FILE_PATH,"rt")
content=fh.read()
fh.close()
print(content)

## using with
with open(FILE_PATH,"rt") as file:
    cont = file.read()

print(cont)

## adding new line
with open(FILE_PATH,"at") as file:
    file.write("Hi test")

fhn = open(FILE_PATH,"rt")
new_cont=fhn.read()
fhn.close()
print(new_cont)

filename = Path("/media/tyagi/Code-Lab/Python-Lab/python-learning-lab/Basic-fundamental/FileHandling/newtest.txt")

if filename.exists():
    print("File exist , Cannot creat")
else:
    print("File creating")
    fh=open(filename,"xt")
    fh.write("Hello this is new file")
    fh.close()
    with open(filename,"rt") as myfile:
        cont=myfile.read()
        myfile.close()
        print(cont)
    


