class Alphavit:
    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = letters

    def print(self):
        print(f"Літери алфавіту {self.lang}: {', '.join(self.letters)}")

    def letters_num(self):
        return len(self.letters)


class EngAlphabet(Alphavit):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def s_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return self._letters_num

    @staticmethod
    def example():
        return "Hello, World!"


def main():
    eng = EngAlphabet()
    eng.print()
    print("Кількість літер:", eng.letters_num())
    print("Чи 'F' англійська літера?", eng.s_en_letter('F'))
    print("Чи 'Щ' англійська літера?", eng.s_en_letter('Щ'))
    print("Приклад тексту:", EngAlphabet.example())


if __name__ == "__main__":
    main()