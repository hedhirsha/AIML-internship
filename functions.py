def count_vowels(string):
    vowels ="aeiouAEIOU"
    vowel = 0
    consonant = 0
    for char in string:
        if char in vowels:
            vowel +=1
             
        elif char.isalpha():
            consonant+=1
    return vowel, consonant
print(count_vowels("i love python"))

#isogram
def is_isogram(word):
    word = word.lower()
    return len(set(word))==len(word)
print(is_isogram("texts"))

#longest word in a sentence

def longest_word(string):
    term =string.split()
    longest = term[0]
    for word in term:
        if len(word)>len(longest):
            longest = word
    return longest
print(longest_word("i love python programming"))

#removing punctuations

def punc_remove(string):
    result = ""
    for char in string:
        if char.isalnum() or char.isspace():
            result += char

    return result

print(punc_remove("Hello! welcome, all !"))


#duplicating the characters

def dup_char(word):
    result = ""
    for char in word:
        result =result + char*2
    return result

print(dup_char("cat"))

# missing numbers
def find_miss_numbers(arr , n):
    count = 0
    arrsum = 0
    
    
    for i in range(1,n+1):
        
        count += i

        
    for num in arr:
        arrsum += num
    missing = count - arrsum
    return missing
            
print(find_miss_numbers([1,2,4,5],5))
      
# finding 2nd most largest number
def  sec_large(arr):
    first_largest = arr[0]
    second_largest = arr[0]

    for num in arr:
        if num > first_largest:
            second_largest = first_largest
            first_largest = num
        elif num< first_largest and num > second_largest:
            second_largest= num

    return second_largest
    

print(sec_large([1,2,3,4,5]))

def mov_zero(arr):
    result = []
    zero = []
    for num in arr:
        if num != 0:
            result.append(num)

        else:
            zero.append(num)
    return result+ zero
print(mov_zero([1,2,3,0,5,0]))

def comm_elem(arr1,arr2):
    soln = []
    for num in arr1 :
        if num in arr2 and num not in soln:
            soln.append(num)

    return soln
print(comm_elem([1,2,3,4,5],[1,3,5,6,7]))

def rotate_list(arr,k):
  
    k = k%len(arr)


    return arr[k:]+arr[:k]

print(rotate_list([1,2,3,4,5],2))

def fibonacci(n):
    if n == 0:
        return 0
    elif n==1:
        return 1
    else:
         return fibonacci(n-1) +fibonacci(n-2)

print(fibonacci(7))        

def per_num(n):
    sum = 0
    for i in range(1,n):
        if n%i ==0:
            sum +=i

    if sum == n:
        print("perfect number")
    else:
        print("not a perfect number")

per_num(6)

def sum_pos(n):
    if n< 10:
        return n
    else:
        return n%10 + sum_pos(n//10)
    

print(sum_pos(112))

def gcd(arr):
    gcd = 1
  
    for i in range(1 , min(arr)+1):
        count = 0
        for j in arr:
            if j%i ==0:
                count+=1
        if count == len(arr):
            gcd = i

    return gcd
print(gcd([12,18,24]))

def prime_fact(n):
    factors =[]
    for i in range (2,n+1):
        count = 0
        for j in range(1,i+1):
            if i % j == 0:
                count +=1
        if count ==2:
            if n%i == 0:
                factors.append(i)
    return factors
print(prime_fact(12))

def merge_dic(d1,d2):
    result1 = d1.copy()
    for key in d2:
        if key in result1:
            result1[key] += d2[key]
        else:
            result1[key]=d2[key]
    return result1

print(merge_dic({'a':10,'b':20,'c':30},{'a':5,'d':2,'c':10}))

def non_rep(string):
    for char in string:
        if string.count(char)==1:
            return char

    return None 

print(non_rep("people"))

def invert_dic(dic1):
    
    new_list ={}
    for k,v in dic1.items():

        if v in new_list:
            new_list[v].append(k)
        else:  
            new_list[v] =[k]
 
    return new_list
print(invert_dic({'a':10,'b':10,'c':5}))

def avg_scor(dic):
    total = 0
    more_avg =[]

    for k in dic:
        total+=dic[k]
    avg = total / len(dic)

    for k in dic:
        if dic[k]>avg:
            more_avg.append(k)

    return more_avg
print(avg_scor({'abi':100,'bav':70,'inba':50}))
 

def group_words(words):
    result ={}
    for word in words:
        first = word[0]

        if first in result:
            result[first].append(word)

        else:
            result[first]=[word]
    return result

print(group_words(['apple','ant','ball','bat','dog','elephant']))


        

    
       
    


    

        
            
    




  