# s = 'E3ng4in9 _e6er2in5g'
# count = 0 
# for ch in s :
#     if '0'<= ch <= 'z':
#         count +=1

# print(count)

# s = 'E3ng4in9 _e6er2in5g'
# count = 0
# ind = 0
# while ind != len(s):
#     if '0'<= s[ind] <='z':
#         count +=1
#     ind +=1
# print(count)



# num=123
# Sum=0
# while num != 0:
#     rem = num%10
#     Sum+=rem
#     num//=10
# print(Sum)
    

def Sum (num):
 if num == 0 :
   return 'no is 0'
 
 else :
     res=int()
     while num > 0:
        a = num % 10 
        if a % 2 == 0:
           res = res + a
        num //= 10
 return res

num=123456
print(Sum(num))




