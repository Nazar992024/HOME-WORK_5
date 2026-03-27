class Music:
    def __init__(self, genre):
        self.genre = genre

    def play(self):
        print(f"Грає {self.genre}")

class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

    def charge(self):
        print(f"Заряд: {self.capacity}%")

# Множинне успадкування
class Player(Music, Battery):
    def __init__(self, genre, capacity, name):
        Music.__init__(self, genre)
        Battery.__init__(self, capacity)
        self.name = name

    def start(self):
        print(f"Плеєр {self.name} ввімкнено")
        self.play()
        self.charge()

# Створюємо об'єкт
my_mp3 = Player("Rock", 100, "Sony")
my_mp3.start()