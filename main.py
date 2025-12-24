print("welcome to my calculator!")


#while loop prevents anything other than an accepted number/decimal
while True:
    try:
        #Allows the user to input the first number
        first_number = float(input("type your first number: "))
        break
        #Makes sure it's a valid number
    except ValueError:
        print("Please enter a valid number!!!")
#floats the inputted number
first_number =  float(first_number)

#while loop prevents anything other than an accepted number/decimal
while True:
    try:
        #Allows the user to unput the second number
        second_number = float(input("type your second number: "))
        break
        #Makes sure it's a valid number
    except ValueError:
        print("Please enter a valid number!!!")
#floats the inputted number
second_number = float(second_number)

#This function is the outline for the addition code
def addition(a, b):
    #Returns the value as a+b
    return a + b
#This function is the outline for the subtraction code
def subtraction(a, b):
    return a - b
#This function is the outline for the multiplication code
def multiplication(a, b):
    return a * b
#This function is the outline for the division code
def division(a, b):
    #This code makes sure you can divide by 0
    if b == 0:
        return "You can't divide by zero"
    return a / b

#Asks the user to type the option of which arithmetic operation they want the calculator to perform
while True:
    print("[1] Press one to add")
    print("[2] Press two to subtract")
    print("[3] Press three to multiply")
    print("[4] Press four to divide")
    print("[5] Press five to exit")
    choice = input("Please enter the number of your choice")
    #This runs the code is "5" is typed
    if choice =='5':
            print("Exiting Calculator now...")
            break
    # This runs the code is "1" is typed
    elif choice =='1':
        #prints out the answer using the numbers and functions from earlier
        print("Answer:", addition(first_number, second_number))
    elif choice =='2':
        #prints out the answer using the numbers and functions from earlier
        print("Answer:", subtraction(first_number, second_number))
    elif choice =='3':
        #prints out the answer using the numbers and functions from earlier
        print("Answer:", multiplication(first_number, second_number))
    elif choice =='4':
        #prints out the answer using the numbers and functions from earlier
        print("Answer:", division(first_number, second_number))
    else:
        #prints out an error telling the user to type a valid number
        print("Please enter a valid number from 1-5!!!")