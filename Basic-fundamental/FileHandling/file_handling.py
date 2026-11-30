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

