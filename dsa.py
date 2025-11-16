#Reverse a string
'''n="Hello world"
def reverse_string(s):
    return s[::-1]
print(reverse_string(n))'''
#palindrome
'''def is_palindrome(s):
    return s==s[::-1]
print(is_palindrome("madam"))'''
#find max element in an array
'''def largest_num(arr):
    return max(arr)
print(largest_num([10,20,30,40,50]))'''
#find second largest num:
'''def second_largest(arr):
    uniqueu=list(set(arr))
    uniqueu.sort()
    return uniqueu[-2]
print(second_largest([10,20,30,40,598,7879]))'''
#reverse an array(without using reverse())
'''def reverse_num(s):
    return s[::-1]
print(reverse_num([10,20,30,40,50]))'''
#find the missing num:
'''def missing_num(arr):
    n=len(arr)+1
    total=n*(n+1)//2
    return total-sum(arr)
print(missing_num([1,2,4,5]))'''
#fibonacci:
'''def fibonacci(n):
    a,b=0,1
    for i in range(n):
       print(a,end=" ")
       a,b=b,a+b
fibonacci(6)'''
#Bubble sort:
'''n=[64, 34, 25, 12, 22, 11, 90]
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
print(bubble_sort(n)) '''
#swapping:
'''n=[64, 34, 25, 12, 22, 11, 90]
def bubble_sort(arr):
    n=len(arr)
    for i in range(n-1):
        swapped=False
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped=True
        if not swapped:
            break
    return arr
print(bubble_sort(n))'''

#factorial using recursion
'''def factorial(n):
    if n==0 or n==1:
        return 1
    return n *factorial(n-1)
print(factorial(5))'''

#Find the Sum of All Elements in an Array
'''n=[5, 10, 15, 20]
def sum_num(arr):
    total=0
    for num in arr:
        total+=1
    return total
print(sum_num(n))'''

##stack
'''from collections import deque
queue=deque()
queue.append("person1")
queue.append("person2")
queue.append("person3")
print("Queue:",queue)
queue.popleft
print("After serving one:",queue)'''
##array:
'''marks = [90, 85, 88, 92]
print("Student marks:", marks)
print("2nd subject marks:", marks[1])'''
#count vowels in a string
'''def count_vowels(s):
    vowels='aeiouAEIOU'
    return sum(1 for ch in s if ch in vowels)
print(count_vowels("Madhuri"))'''

#Find Maximum and Minimum in a List
'''lst=[10,20,30,40,50]
def max_min(arr):
    return max(lst),min(lst)
print(max_min(lst))'''

#Remove Duplicates from a List
'''lst=[10,20,30,40,50,30]
def remove_duplicates(arr):
    return list(set(lst))
print(remove_duplicates(lst))'''
#Right angled triangle:
'''rows=5
for i in range(1,rows+1):
    print("*"* i)'''

#inverted right angled triangle:
'''rows=5
for i in range(rows,0,-1):
    print("*"* i)'''
    
#Pyramid Pattern
'''rows=5
for i in range(rows):
    print(" "*(rows-i-1)+"*"*(2*i+1))'''
#inverted
'''rows=5
for i in range(rows,0,-1):
    print(""*(rows-i)"*"*(2*-i-1))'''
#diamond:
'''rows=5
for i in range(rows):
    print(""*(rows-i-1)+"*"*(2*i+1))
for i in range(rows -2,-1,-1):
    print(""*(rows-i)+"*"*(2*i+1))'''