import random
import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def load_words():
    words = []
    try:
        f = open('words.txt', 'r', encoding='utf-8')
        for line in f:
            line = line.strip()
            if line:
                parts = line.split(',')
                word = parts[0].lower()
                desc = parts[1]
                words.append([word, desc])
        f.close()
    except:
        print("Файл words.txt не найден!")
        words = [['солнце', 'звезда'], ['компьютер', 'устройство']]
    return words


def load_gallows(n):
    try:
        f = open(f'gallows{n}.txt', 'r', encoding='utf-8')
        text = f.read()
        f.close()
        return text
    except:

        pics = [
            "\n  _____\n  |/   \n  |    \n  |    \n  |    \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |    \n  |    \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |    |\n  |    \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |   /|\n  |    \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |   /|\\\n  |    \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |   /|\\\n  |   / \n__|___\n",
            "\n  _____\n  |/   |\n  |   ( )\n  |   /|\\\n  |   / \\\n__|___\n",
            "\n  _____\n  |/   |\n  |   (X)\n  |   /|\\\n  |   / \\\n__|___\n"
        ]
        return pics[n]


def show_word(word, guessed):
    result = ""
    for letter in word:
        if letter in guessed:
            result += letter + " "
        else:
            result += "_ "
    return result


def play():
    # Берём слова
    words = load_words()
    word, hint = random.choice(words)
    
    guessed = set()    
    wrong = set()      
    errors = 0          
    
    clear()
    print("="*40)
    print("  ИГРА ВИСЕЛИЦА")
    print("="*40)
    print(f"Подсказка: {hint}")
    print(f"В слове {len(word)} букв")
    input("Нажми Enter...")
    
    while errors < 7:
        clear()
        

        print(load_gallows(errors))
        print(f"\nСлово: {show_word(word, guessed)}")
        print(f"Ошибки: {', '.join(sorted(wrong)) if wrong else 'нет'}")
        print(f"Попыток осталось: {7 - errors}")
        

        win = True
        for letter in word:
            if letter not in guessed:
                win = False
                break
        
        if win:
            print(f"\nПОБЕДА! Слово: {word.upper()}")
            break
        

        letter = input("\nБуква: ").lower().strip()
        
        if len(letter) != 1 or not letter.isalpha():
            print("Нужно одну букву!")
            input("Enter...")
            continue
        
        if letter in guessed or letter in wrong:
            print("Уже называл!")
            input("Enter...")
            continue
        
        if letter in word:
            guessed.add(letter)
            print("Правильно!")
        else:
            wrong.add(letter)
            errors += 1
            print(f"Неправильно! Буквы '{letter}' нет")
        
        input("Enter...")
    

    if errors >= 7:
        clear()
        print(load_gallows(7))
        print(f"\nПРОИГРЫШ! Слово: {word.upper()}")
    
    print("="*40)


while True:
    play()
    again = input("\nЕщё раз? (да/нет): ").lower()
    if again not in ['да', 'yes', 'д', 'y']:
        print("Пока!")
        break
