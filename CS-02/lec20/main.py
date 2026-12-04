# # import statistics

# # t = statistics.median([10,20,10,30,10,20,30])
# # print(t)


# # # 2. - 10,10,10,20,20,30,30  - 20

# str = "Soft Skills"

# print(str[-3::-3])  #

# #  a. lSf       

# print(10-(3**2**2)+144/12)  # 10 - (81) + 12  = 10 - 69 = -59


# import random 

# L = [ 10, 30, 50, 70]

# Lower = random.randint(2,2) # 2
# Upper = random.randint(2,3) # 2,3

# for k in range(Lower, Upper + 1 ): # 2,  2+1,3+1
#     print(L[k],end="@") # L[2]@ = 50@ or L[2]@L[3]@ = 50@70@


f = open("abc.txt",'r')
d = f.read(14)
print(d)  # A paragraph is
f.close()
