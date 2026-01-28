pasuxebi_file = open("pasuxebi.txt","w")
pasuxebi_file.write("")

print("a)")

file1 = open("clients.txt","r")
pasuxebi_file.write("a)\n")
for i in file1:
    a = list(i.split(";"))
    if a[-2] == "Spain" or a[-2] == "Germany":
        pasuxebi_file.write(a[0] + "\n")
file1.close()

print("b)")
file1 = open("clients.txt","r")
c= []
pasuxebi_file.write("b)\n")


for i in file1:
    b = list(i.replace("/", ";").split(";"))

    if b[-1] == "2011\n":
        c.append(b[1])

print(c)
file1.close()


print("g)")
file1 = open("clients.txt","r")

d = []

for i in file1:
    h = list(i.split(";"))

    if h[-2] not in d:
        d.append(h[-2])

print(d)