import random

quest = random.randint(1, 100)

cont = 'y'
while (cont == 'y') :
    guess = int(input("예측값 (1과 100사이)"))

    if (guess > quest) :
        print("정답보다 큽니다")
    elif (guess < quest) : print("정답보다 작습니다")
    else :
        print("정답입니다 !")
        cont ='n'