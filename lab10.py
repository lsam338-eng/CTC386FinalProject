#Lab#10
#Lai Sam

def convertCelsius(fahrenheit):
    Celsius=(fahrenheit-32)*(5/9)
    return Celsius

def showEmoji(mood):
    if mood>8 and mood<=10:
        return "=)"
    elif mood>4 and mood<=8:
        return "=|"
    else:
        return "=("

name=input("Enter your name.")
print("                 Menu                ")
print("_____________________________________")

print ("option 1")
print ("option 2")
print ("option 3")
print ("Option 4")
print ("Option 5")
print ("Option 6")


print("_____________________________________")

print("Hello", name)

menu=int(input("Enter a number to choose an option."))

#Option 1
if (menu==1):
    print("What do you call fake spaghetti? An impasta!")

elif (menu==2):
    for i in range (15):
        print (name)

#Option 3#
elif (menu==3):
    a=int(input("Enter a number."))
    for j in range (a):
        print("Life is given to us for free. How can we repay such a gift except with the fullness of our own life?")

#Option 4#
elif (menu==4):
    b=50
    while (b!=80):
        b=float(input("Enter a number between 0 and 100."))
        if (b<0) or (b>100):
            print("You did not enter a value in the correct range; try again.")
        if (b<80):
            print("You guessed too low.")
        elif (b>80):
            print("You guessed too high.")
    print ("Great, you won! Good job.")

#Option 5#
elif (menu==5):
    x=int(input("Enter the current temperature in Fahrenheit."))
    output=convertCelsius(x)
    print("The temperature in Celsius is",output)

#Option 6#
elif (menu==6):
    mood=-10
    while (mood<1 or mood>10):
        mood=float(input("Enter a number from 1-10 to describe your current mood. 1 being the least happy and 10 being the happiest."))
        if mood <1 or mood>10:
            print("You did not enter a number between 1 and 10.")
    
    emoji=showEmoji(mood)
    print("Thanks for showing me how you're feeling today",emoji)

else:
    print("Enter a number from 1 to 6.")


