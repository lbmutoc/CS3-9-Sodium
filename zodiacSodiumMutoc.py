def main():
    # ask the user for their year of birth.
    try:
        birth_year = int(input("Enter your birth year: "))

        # validate the year using a selection structure.
        if birth_year < 1900:
            print("Invalid Year, it should not be earlier than 1900")
            return

        # the chinese zodiac repeats every 12 years.
        zodiac_signs = [
            "Rat (鼠 / Shǔ)",
            "Ox (牛 / Niú)",
            "Tiger (虎 / Hǔ)",
            "Rabbit (兔 / Tù)",
            "Dragon (龙 / Lóng)",
            "Snake (蛇 / Shé)",
            "Horse (马 / Mǎ)",
            "Goat (羊 / Yáng)",
            "Monkey (猴 / Hóu)",
            "Rooster (鸡 / Jī)",
            "Dog (狗 / Gǒu)",
            "Pig (猪 / Zhū)"
        ]

        # 1900 is the starting year for the Rat.
        zodiac_index = (birth_year - 1900) % 12
        zodiac_sign = zodiac_signs[zodiac_index]

        print(f"Your Chinese Zodiac Sign is : {zodiac_sign}")

    # prevent the program from crashing if the user enters non-numeric input.
    except ValueError:
        print("Invalid input. Please enter a valid year.")


if __name__ == "__main__":
    main()