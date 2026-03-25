# Given a string, remove all the vowels from the string and return the resulting string.
def RemoveVowel(string):
    result=""
    for i in string:
        if i in {'a','e','i','o','u'}:
            continue
        else:
            result+=i
    print(result)
RemoveVowel("what is the tcs?")
RemoveVowel("welcome to tcs digital")