class Diary:
    def __init__(self):
        self.nimekiri = []
        self.loendur = 0

    def add_entry(self, text):
        self.loendur += 1
        sisend = f'{self.loendur}: {text}'
        self.nimekiri.append(sisend)

    def remove_entry(self, number):
        index = number - 1
        if 0 <= index < len(self.nimekiri):
            del self.nimekiri[index]
        else:
            print('Vigane indeks.')

    def __str__(self):
        return '\n'.join(self.nimekiri)
    
class DiaryPersistence:
    @staticmethod
    def save(diary, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            for sisend in diary.nimekiri:
                f.write(sisend + '\n')
    
    @staticmethod
    def load(diary, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            diary.nimekiri = [line.strip() for line in f]
        diary.loendur = len(diary.nimekiri)
    
class DiaryStatistics:
    @staticmethod
    def get_statistics(diary):
        count = len(diary.nimekiri)
        if count == 0:
            avg = 0
        else:
            total_chars = sum(len(sisend) for sisend in diary.nimekiri)
            avg = total_chars / count
        return count, avg

if __name__ == "__main__":

    # Loome Diary objekti (ainult andmed + äriloogika)
    diary = Diary()

    diary.add_entry("Täna oli ilus ilm.")
    diary.add_entry("Õppisin programmeerimist.")
    diary.add_entry("SRP on tegelikult väga loogiline.")

    print("---- DIARY SISU ----")
    print(diary)
    print()

    # Statistika (kasutame staticmethod'e)
    print("---- STATISTIKA ----")
    count, avg = DiaryStatistics.get_statistics(diary)
    print(f"Sissekannete arv: {count}")
    print(f"Keskmine tähemärkide arv: {avg}")
    print()

    # Salvestame faili (EI loo Persistence objekti)
    filename = "diary.txt"
    DiaryPersistence.save(diary, filename)
    print(f"Salvestatud faili: {filename}")
    print()

    # Laeme uuesti failist
    loaded_diary = Diary()
    DiaryPersistence.load(loaded_diary, filename)

    print("---- FAILIST LAETUD ----")
    print(loaded_diary)
    print()

    # Kontrollime, kas loendur töötab edasi
    loaded_diary.add_entry("See lisati pärast laadimist.")

    print("---- PÄRAST UUT LISAMIST ----")
    print(loaded_diary)