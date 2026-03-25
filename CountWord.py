# Given a string and a word, count the number of occurrences of the word in the string. 
def CountWord(s1, s2):
    string=s1.split()
    count=0
    for i in string:
        if i.strip(",.") == s2: # to avoid TCS, or TCS.
            count+=1
    print(count)

CountWord("TCS e global IT company, it has TCS prime, TCS digital and TCS ninja.", "TCS")