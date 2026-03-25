# Given two strings, check if they are anagrams of each other. An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once. Return true if they are anagrams, and false otherwise.
def Anagram(s1,s2):
    if sorted(s1)==sorted(s2):
        return True
    else:
        return False

print(Anagram("tcsdigital", "digitaltcs"))
print(Anagram("tcsninja","tcsdigital"))