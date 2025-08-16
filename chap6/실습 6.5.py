def print_digit_in_Koread(c) :
    korDigit = ("영", "일", "이", "삼", "사", "오", "육", "칠", "팔", "구")
    print(korDigit[c], end="")

def show_digit(n) :
    if n < 0 : print("양의 정수여야 합니다")
    elif n < 10 : print_digit_in_Koread(n)
    else :
        quotient = n // 10
        remainder = n % 10
        show_digit(quotient)
        print_digit_in_Koread(remainder)

show_digit(235); print()
show_digit(9); print()
show_digit(-3)