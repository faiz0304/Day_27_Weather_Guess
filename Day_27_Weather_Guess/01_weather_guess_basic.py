# Project: Weather Guess (Random Choice - Sunny/Rainy)
# Day: 27 - Python Mini Projects Series
# Week 4: OOP & Little Challenges
# Author: Faiz Ur Rehman Ashrafi
# Goal:
#   - Use random module to simulate a simple weather guessing game
#   - User guesses if today's weather is 'sunny' or 'rainy'
#   - Program randomly chooses weather and checks user guess

from random import choice

print("=== Weather Guess Game ===\n")

# Randomly select weather condition
weather = choice(["Sunny", "Rainy"])

# Ask user for input
print("Can you guess today's weather?")
print("Options: Sunny or Rainy")

# Clean user input for better matching
user_input = input("\nEnter Your Guess: ").strip().capitalize()

# Show actual weather
print(f"\nActual weather: {weather}")

# Compare user guess and actual weather
if user_input == weather:
    print("\nCorrect guess! You predicted the weather right.")
else:
    print("\nOops! Wrong Guess. Better Luck Next Time!")

print("\nThanks for playing!")
