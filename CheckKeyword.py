# Given a word, check if it is a keyword in the Go programming language.
def CheckKeyword(word):
    if word in ("case", "break", "continue", "default", "defer", "else", "for", "func", "if", "map", "range", "return", "struct", "type", "var"):
        print(f"{word} is a keyword")
        return True
    else:
        return False
# Create a set of keywords outside the function for maximum speed
KEYWORDS = {"case", "break", "continue", "default", "defer", "else", "for", 
            "func", "if", "map", "range", "return", "struct", "type", "var"}

def CheckKeyword(word):
    if word in KEYWORDS:
        print(f"{word} is a keyword")
        return True
    return False
CheckKeyword("break")
CheckKeyword("myname")

# Create a set of keywords outside the function for maximum speed
KEYWORDS = {"case", "break", "continue", "default", "defer", "else", "for", 
            "func", "if", "map", "range", "return", "struct", "type", "var"}

def CheckKeyword(word):
    if word in KEYWORDS:
        print(f"{word} is a keyword")
        return True
    return False
CheckKeyword("case")
CheckKeyword("myname")

#Except this we can use dictionary to store keywords and check if the word is present in the dictionary or not. This will also give us O(1) time complexity for checking the keyword. e.g.
#KEYWORDS = {"case": True, "break": True, "continue": True, "default": True, "defer": True, "else": True, "for": True, "func": True, "if": True, "map": True, "range": True, "return": True, "struct": True, "type": True, "var": True}
