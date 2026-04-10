#Question 1 
def func_1(i):
    reversed_str=i[::-1]
    second_chr=i[::2]
    return reversed_str,second_chr

#Question 2
l1=[1,2,3,4,5]
squared_l1=[i*i for i in l1]
print(squared_l1)

#Question 3
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

#Question 4
def odd_index(l2):
    for index,num in enumerate(l2):
        if num%2!=0:
            return index
    
#Question 5
def rotate_right(lst, k):
    if not lst:                    
        return lst
    k = k % len(lst)               
    return lst[-k:] + lst[:-k]     

#Question 6
def dict_by_list(l1,l2):
    return dict(zip(l1,l2))

#Question 7
def manual_iterator(list_1):
    iterator=iter(list_1)
    print("Manually iterating the List : ")
    while True:
        try:
            item=next(iterator)
        except StopIteration:
            print("End of list reached...")
            break
        
#Question 8
def flatten_nested_list(nested_list):
    return [item for sublist in nested_list for item in sublist]

#Question 9
def is_pailindrome(inp):
    check=inp.lower().replace(" ","")
    check_2=check[::-1]
    if check==check_2:
        return True
    
#Question 10
def second_largest(nums):
    if len(nums) < 2:
        return None
    if nums[0] > nums[1]:
        first = nums[0]
        second = nums[1]
    else:
        first = nums[1]
        second = nums[0]
    for i in range(2, len(nums)):
        if nums[i] > first:
            second = first
            first = nums[i]
        elif nums[i] > second and nums[i] != first:
            second = nums[i]
    return second

# Q1
print("Q1:", func_1("HelloWorld"))
    
# Q2
print("Q2:", squared_l1)
    
# Q3
print("Q3:", char_frequency("hello world"))
    
# Q4
print("Q4:", odd_index([10, 15, 20, 25, 30, 35]))
    
# Q5
print("Q5:", rotate_right([1, 2, 3, 4, 5], 2))
    
# Q6
print("Q6:", dict_by_list(["name", "age", "city"], ["Ali", 20, "Lahore"]))    
# Q7
manual_iterator([10, 20, 30, 40])
print()   
    
# Q8
print("Q8:", flatten_nested_list([[1, 2], [3, 4], [5, 6]]))
    
# Q9
print("Q9: 'radar'  →", is_pailindrome("radar"))
print("Q9: 'hello'  →", is_pailindrome("hello"))
    
# Q10
print("Q10:", second_largest([10, 5, 8, 20, 15, 20]))
print("\nAll questions executed successfully!")