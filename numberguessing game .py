#random 
import random
secret_number = random.randint(1,50)
attempts = 0
while True:
    try:
        number = int(input("Guess the number from 1 to 50 :"))
    except ValueError:
        print("Enter only numbers..")
        continue
    attempts += 1
    if number > secret_number:
        print("Secret number is less than",number)
    elif number < secret_number:
        print("Secret number is greater than",number)
    elif number == secret_number:
        print("Correctly guessed in ",attempts,"....")
        break