# Given two strings, count the number of occurrences of characters from the second string in the first string. Return the count.
def CountOcc(s1,s2):
    if not (s1.islower() and s2.islower()):
        print("false")
        return False
    count=0
    for i in s2:
        for j in range (len(s1)):
            if i == s1[j]:
                count+=1
    print(count)
CountOcc("developer","dev")
CountOcc("helloworld", "do")
CountOcc("Helloworld", "do")