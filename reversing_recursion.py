input_word = input("Enter Word to be Reversed: ")

def reverse(word):
    if len(word) == 0:
        return ""
    
    letter = word[0]
    remaining_word = word[1:]
    reverse_word = reverse(remaining_word) + letter
    print(reverse_word)

    return reverse_word



rev_wrd = reverse(input_word)

print("-----------------------------")
print(rev_wrd)

