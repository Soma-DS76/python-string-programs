s = 'E3ng4in9 _e6er2in5g'
count = 0
for ch in s :
    if  '0'<= ch <='9':
        count += 1

print(count)

s = 'E3ng4in9 _e6er2in5g'
count = 0
ind = 0
while ind != len(s):
    if '0'<= s[ind] <='9':
        count +=1
    ind +=1
print(count)


