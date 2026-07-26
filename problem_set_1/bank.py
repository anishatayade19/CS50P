# implement a program in Python that prompts the user for a greeting and then outputs the equivalent number of dollars as an integer. Assume that the user will input a string.
text = input("Greeting:").lower().strip()
if text.startswith("hello") :
    print ("$0")
elif text.startswith("h") :
    print ("$20")
else :
    print ("$100")       
