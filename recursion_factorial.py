# 1. recursion is calling the function itself in it's own body
# 2. recursion will always have a return
# 3. recursion will always have a deadend

input_number = int(input("Enter a number to calculate factorial: "))

def factorial(num):
    #writing down the condition
    if num <= 1:
        return num
    
    ans = num * factorial(num -1)
    print(ans)
    return ans

factorial_answer = factorial(input_number)

print("**************************************")

print(factorial_answer)



