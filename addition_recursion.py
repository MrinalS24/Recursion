input_number = int(input("Enter Number: "))

def addition(number):
    if number <= 1:
        return number
    
    ans = number + addition(number -1)
    print(ans)

    return ans


addition_answer = addition(input_number)
print("--------------------------")
print(addition_answer)
