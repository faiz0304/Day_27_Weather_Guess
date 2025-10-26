# Project: Weather Guess (Random Choice - Sunny/Rainy)
# Day: 27 - Python Mini Projects Series
# Week 4: OOP & Little Challenges
# Author: Faiz Ur Rehman Ashrafi

from random import choice


class Weather:
    def __init__(self):
        # Randomly decide weather when object is created
        self.weather = choice(["Sunny", "Rainy"])

    def check_weather(self, guess: str):
        """Compare user's guess with the actual weather."""
        if self.weather == guess.capitalize():
            print("\nCorrect guess! You predicted the weather right.")
        else:
            print("\nOops! Wrong Guess. Better Luck Next Time!")

    def show_actual_weather(self):
        """Display the actual weather condition."""
        print(f"\nActual weather: {self.weather}")


def main():
    w = Weather()
    print("\nCan you guess today's weather?")
    print("Options: Sunny or Rainy")

    guess = input("\nEnter Your Guess: ").strip()

    # Validate user input
    if guess.capitalize() not in ["Sunny", "Rainy"]:
        print("\nInvalid choice! Please enter 'Sunny' or 'Rainy'.")
        return

    # First check result, then show the real weather
    w.check_weather(guess)
    w.show_actual_weather()

    print("\nThanks for playing!")


if __name__ == "__main__":
    print("=== Weather Guess Game ===\n")
    main()
