s = 'engineering'
res = str()
for ch  in s:
    if ch not in res:
       res = res+ch
print(res)

s = 'engineering'
ind = 0
res= str()
while ind != len(s):
    if s[ind] not in res:
        res = res+s[ind]
    ind +=1

print(res)

