# num=[1,2,3,4,5,6,7,8,9,10]
# sum_even=0
# for i in range(1,11):
#     if i%2==0:
#      sum_even+=i
#     print(sum_even)

# lst=[1,2,3]
# print(len(lst))
# lst.append(4)
# print(lst[-1])

# a=[0]*3
# a[1]=5
# print(a)
    

# for i in range (1,4):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# def reverse_string(s):
#     return s[::-1]

# text = input("Enter a string: ")
# reversed_text = reverse_string(text)
# print("Reversed string:", reversed_text)


# num=""
# for i in range(0,5):
#     num+=str("*")
#     print(num)


# for x in range(1,6):
#     str=0
# #     for y in range(x):
# #         str=str*10+x
# #     print(str)


# for x in range(1,6):
#     str=0
#     for y in range(x+1):
#         str=str*10+y
#     print(str)

# for x in range(97,102):
#     str=""
#     for y in range(97,x+1):
#         str+=chr(x)
#     print(str)


# for x in range(97,102):
#     str=""
#     for y in range(97,x+1):
#         str+=chr(y)
#     print(str)


# name="something"
# name1=""
# for x in name:
#     name1+=x
#     print(name1) 





# for x in range(0,6):
#     str1=""
#     for y in range(x+1) :
#      str1=str(x**2)*y
#     print(str1)
    





for x in range(1,6):
    square=x*x
    sum=0
    for y in range(x) :
        if x>3:
         sum=sum*100+ square
        else:
            sum=sum*10+ square
    print(sum)
    
    






















