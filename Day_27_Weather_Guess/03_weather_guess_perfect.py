# Project: Weather Guess (Random Choice - Sunny/Rainy/Cloudy)
# Day: 27 - Python Mini Projects Series
# Week 4: OOP & Little Challenges
# Author: Faiz Ur Rehman Ashrafi

from random import choice


class Weather:
    def __init__(self):
        # Available weather options
        self.weather_options = ["Sunny", "Rainy", "Cloudy"]

    def play(self):
        """Run the game logic."""
        print("=== Weather Guess Game ===\n")
        print("Can you guess today's weather?")
        print("Options: Sunny, Rainy, or Cloudy")

        user_guess = input("\nEnter your guess: ").strip().capitalize()
        actual_weather = choice(self.weather_options)

        # Input validation
        if user_guess not in self.weather_options:
            print("\nInvalid Choice! Please enter 'Sunny', 'Rainy', or 'Cloudy'.")
            return

        # Show actual weather and result
        print(f"\nActual Weather: {actual_weather}")

        if user_guess == actual_weather:
            print("\nCorrect guess! You predicted the weather right.")
        else:
            print("\nOops! Wrong Guess. Better Luck Next Time!")

        print("\nThanks for playing!")


def main():
    game = Weather()
    game.play()


if __name__ == "__main__":
    main()
