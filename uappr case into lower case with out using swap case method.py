s= 'we will Get  p* or p1'
v = ''
for ch in s:
    if 'a'<=ch<='z':
        v += chr(ord(ch)-32)
    elif  'A'<=ch<='Z' :
         v += chr(ord(ch)+32)
    else:     
         v += ch
print(v)
   
