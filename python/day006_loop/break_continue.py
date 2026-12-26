#break statement
for i in range(10):
    if i==5:
        break
    print(i)

print("break statement executed")
#continue statement
for i in range(10+1):
    if i==5:
        continue
    print(i)
print("continue statement executed")

#pass statement
for i in range(10):
    if i==5:
        pass
    print(i)
print("pass statement executed")