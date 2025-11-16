s = 'E3ng4in9 _e6er2in5g'
count = 0
for ch in s:
     if 'a'<= ch <= 'z' or  'A' <= ch <= 'Z' :
       count += 1
print(count)

s = 'E3ng4in9 _e6er2in5g'
count = 0
ind = 0
while ind != len(s):
    if 'a'<= s[ind] <= 'z' or  'A' <= s[ind] <= 'Z' :
       count += 1
    ind += 1
print(count)
