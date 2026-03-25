# Given a list of strings, find the longest common prefix among them. If there is no common prefix, return an empty string "".
def FindPrefix(strs):
    if not strs:
        return ""
    strs.sort()
    firstElement=strs[0]
    lastElement=strs[-1]
    prefix=""
    for i in range(min(len(firstElement), len(lastElement))):
        if firstElement[i] == lastElement[i]:
            prefix+=firstElement[i]
        else:
            break
    print(prefix)
    
FindPrefix(["tcsninja", "tcsdigital", "tcsprime"])
FindPrefix(["flower","flow","flight"])