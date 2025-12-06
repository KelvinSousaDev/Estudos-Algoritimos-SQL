# Desafio: sWAP cASE (HackerRank)
# Link: https://www.hackerrank.com/challenges/swap-case/problem
# Objetivo: Inverter Strings sem usar .swapcase().

def swap_case(s):
    inverter = ''
    
    for letter in s:
        if letter.isupper():
            inverter += letter.lower()
        elif letter.islower():
            inverter += letter.upper()
        else:
            inverter += letter
            
    return inverter

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)