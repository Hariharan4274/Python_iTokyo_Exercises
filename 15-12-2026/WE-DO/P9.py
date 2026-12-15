phrase = input("Enter a phrase: ")
cleaned = phrase.lower().replace(" ", "")

if not cleaned:
    print("No text entered")
else:
    print(f"Cleaned phrase: {cleaned}")
    if cleaned == cleaned[::-1]:
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")
