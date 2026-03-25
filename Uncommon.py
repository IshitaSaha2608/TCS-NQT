# Python program to find uncommon characters from two strings
def Uncommon(s1, s2):
    ls=set()
    for i in s1:
        if i not in s2:
            ls.add(i)
    for i in s2:
        if i not in s1:
            ls.add(i)
    result = "".join(sorted(ls))
    print(result)
Uncommon("digital","ninja")
Uncommon("digitall","ninjas")