for i in range(1,11):
    print(i)


for i in range(2,21,2):
    print(i)

for i in range(1,16,2):
    print(i)

n = 5
for i in range (1,11):
    print(i*n)

n1 = "python"
for char in n1:
    print(char)

count = 0
for x in range(1,11):
    count+=x
print(count)

for i in range(1,11):
    print(i*i)


string = "banana"
counts = 0
for chars in string:
    counts+= (chars =='a')
print(counts)

list1 = ['book','pen','pencil','eraser']
for i in list1:
    print(i)

for i in range(10,0,-1):
    print(i)

n2 = 1234
rev = 0
for  i in range(len(str(n2))):
    digit = n2%10
    rev = rev * 10 + digit
    n2 = n2 // 10
print(rev)


n3 = 153
temp = n3
total  = 0
for i in range(len(str(n3))):
    digit = temp% 10
    total += digit **len(str(n3))
    temp = temp//10
if total == n3:
    print('It is a armstrong number')
else:
    print('it is not a armstrong number')


n4 = "malayalam"
rev = ''
for i in n4:
    rev = i + rev
if  n4 == rev:
    print(n4,"is a palindrome")
else:
    print(n4,"it id not a palindrome")

n5 = 12345
count = 0
for i in range(len(str(n5))):
    count += 1

print(count)

count = 0 
for i in range(len(str(n5))):
    digit = n5%10
    count= digit +count
    n5 = n5//10
print(count)

n6=123456
largest = 0
for i in range(len(str(n6))):
    digit = n6%10
    if digit>largest:
        largest = digit
    n6 = n6//10
print(largest)

count1 = 0
for i in range(1,11):
    if i%2==0:
        count1+=i
print(count1)

yr1 = 2000
yr2 = 2010 
for yr in range(yr1,yr2+1):
    if yr%4==0:
        print(yr)

# n = int(input("how many numbers?"))
# total = 0
# for i in range(n):
#     num = int(input("enter numbers for avg"))
#     total += num
# avg = total / n

# print(avg)

n = 8
count = 0
for i in range(1,8):
    if n%i ==0:
        count+=1

if count ==2:
    print('it is a prime number')
else:
    print('it is not a prime number')



for i in range(1,101):
    count = 0
    for j  in range(1,i+1):
        if i%j ==0:
            count+=1
    if count ==2:
        print(i)


# n = int(input("how many numbers"))
# numbers = []
# for i in range(n):
#     num = int(input("enter numbers "))
#     numbers.append(num)

# small = min(numbers)
# for i in range(1,small+1):
#     count = 0

#     for num in numbers:
#         if num%i ==0:
#             count += 1

#     if count== n:
#         gcd = i
# print(gcd)

# n = int(input("how many numbers?"))
# numbers = []
# for i in range(n):
#     numbers.append(int(input("enter number: ")))
# largest = max(numbers)

# for i in range(largest, 1 + largest*max(numbers),largest):
#     count =0

#     for num in numbers:
#         if i%num == 0:
#             count += 1

#     if count==n:
#         print(i)
#         break

for i in range(1,6):
    for j in range(i):
        print("*" ,end ="")
    print()

for i in range(5,0,-1):
    for j in range(i):
        print("*",end = "")
    print()


for i in range(1,6):
    for j in range(i,i+1):
        print(j,end = "")
    print()
    
for i in range(5,0,-1):
    for j in range(5,i-1,-1):
        print(j,end = "")
    print()

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end = "")
    for k in range(1,i+1):
        print("*",end = " ")
    print()


     
