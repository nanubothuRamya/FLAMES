a = input("enter cute boy name:")
b = input("enter cute girl name:")

a1 = list(a)
b1 = list(b)

# remove common letters
for i in range(len(a1)):
    for j in range(len(b1)):
        if a1[i] == b1[j]:
            a1[i] = '2'
            b1[j] = '2'
            break

print(a1)
print(b1)

# count remaining letters
cnt = a1.count('2') + b1.count('2')
cnt = (len(a1) + len(b1)) - cnt

# FLAMES logic
res = list("FLAMES")
index = 0

while len(res) > 1:
    index = (index + (cnt - 1)) % len(res)
    res.pop(index)

print("Result:", res[0])




            


