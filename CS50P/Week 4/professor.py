import random

def main():
    level = get_level()
    score = name(level)
    print("Score: ", score)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1,2,3]:
                return level
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        x = random.randint(0,9)
        y = random.randint(0,9)
    elif level == 2:
        x = random.randint(10,99)
        y = random.randint(10,99)
    else:
        x = random.randint(100,999)
        y = random.randint(100,999)
    return x,y

def number(x,y):
    n = 1
    while n <= 3:
        try:
            respuesta = int(input(f" {x} + {y} = "))
            if respuesta == (x + y):
                return True
            else:
                n += 1
                print("EEE")
        except:
            n += 1
            print("EEE")
    print(f"{x} + {y} = {x+y}")
    return False

def name(level):
    count_round = 1
    score = 0
    while count_round <=10:
        x, y = generate_integer(level)
        response = number(x,y)
        if response == True:
            score += 1
        count_round += 1
    return score

if __name__ == "__main__":
    main()
