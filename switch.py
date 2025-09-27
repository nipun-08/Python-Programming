a=input()
if len(a)==1:
    match a:
        case 'a': print("Vowel")
        case 'e': print("Vowel")
        case 'i': print("Vowel")
        case 'o': print("Vowel")
        case 'u': print("Vowel")
        case _: print("consonant")
else:
    print("invalid character")
