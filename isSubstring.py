# Given two strings, check if the second string is a substring of the first string. Return true if it is a substring, and false otherwise.
def CheckSubstring(s1,s2):
    if len(s1)<len(s2):
        return False
    if s2 in s1:
        return True
    else:
        return False

print(CheckSubstring("lope", "developer"))
print(CheckSubstring("developer","del"))
print(CheckSubstring("developer","lope"))