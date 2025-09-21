class IntegerToRoman:
    def __init__(self):
        self.roman_map = {
            1: "I",
            2: "II",
            3: "III",
            4: "IV",
            5: "V",
            6: "VI",
            7: "VII",
            8: "VIII",
            9: "IX",
            10: "X",
            50: "L",
            100: "C",
            500: "D",
            1000: "M"
        }

    def convert(self, number):
        if number in self.roman_map:
            return self.roman_map[number]
        else:
            return "Not supported in this version"


print("Welcome to Integer to Roman Converter")
itr = IntegerToRoman()

while True:
    num = int(input("Enter a number (1-10, 50, 100, 500, 1000): "))
    print("Roman numeral:", itr.convert(num))

    option = int(input("Enter 0 to try another number or 1 to exit: "))
    if option:
        break
