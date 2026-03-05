print("===================================")
print(" NUMBER GUESSING GAME ")
print("===================================")
# Secret number is fixed
secret_number = 25
print("\nI have selected a number between 1 and 50.")
print("Try to guess the correct number!")
attempts = 0
guess = 0
while guess != secret_number:

 guess = int(input("\nEnter your guess: "))
 attempts = attempts + 1

 if guess < 1 or guess > 50:
 print("Please enter a number between 1 and 50.")

 elif guess < secret_number:
 print("Your guess is too low.")

 elif guess > secret_number:
 print("Your guess is too high.")

 else:
 print("\nCongratulations!")
 print("You guessed the correct number.")
 print("Total attempts:", attempts)
print("\nThank you for playing the game!")