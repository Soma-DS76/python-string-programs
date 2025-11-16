s= 'we will Get  p* or p1'
result = str()
for ch in s:
    if ch.islower() == True:
       convert =ord(ch)-32
       b=chr(convert)
       result += b
    else:
      result += ch
print(result)    


s= 'we will Get  p* or p1'
v = ''
for ch in s:
    if 'a'<=ch<='z':
        v += chr(ord(ch)-32)
    else:
        v += ch
print(v)

