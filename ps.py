# def is_prime(n):
#     if n<=1:
#      return False
#     for i in range(2,n+1):
#         if n%i==0:
#             return False
            
#     return True
# n=int(input("enter a number:"))
# print(is_prime(n))


# def isprime(n):
#     if n<=1:
#      return False
#     for i in range(2,n):
#         if n%i==0:
#            return False
#     return True
# n1=int(input("enter a number"))
# n2=int(input("enter a number"))



# count=0
# for i in range(n1,n2+1):
#    if isprime(i):
#       count+=1
# print(count)
   




# n1="111"
# n2="100"
# sum=0
# j=0
# for i in range(len(n1)-1,-1,-1):
#     sum+=int(n1[i])*(2**j)
#     j+=1
# k=0
# for i in range(len(n2)-1,-1,-1):
#     sum+=int(n2[i])*(2**k)
#     k+=1
# print(str(bin(sum))[2:])




# s=input("enter a name:")
# res=s[0]
# count=1
# for i in range(1,len(s)):
#     if s[i]==s[i-1]:
#         count+=1
#         if count<3:
#             res+=s[i]
#     else:
#         count=1
#         res+=s[i]
# print(res)


# rupees=100
# total_choc=rupees
# wrappers=rupees
# while wrappers>=3:
#     extra=wrappers//3
#     total_choc+=extra
#     wrappers=extra+wrappers%3
# print(total_choc)




class a:
    def __init__(self,val):
        self.val=val
    def show(self):
        print("a:",self.val)
class b(a):
    def show(self):
        print("b:", self.val)
class c(a):
    def show(self):
        print("c:",self.val)
class D(b,c):
    pass
d_d=D(50)
d_d.show()     



        
















