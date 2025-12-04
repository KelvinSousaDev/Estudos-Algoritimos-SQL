# Desafio: Nested Lists (HackerRank)
# Link: https://www.hackerrank.com/challenges/nested-list/problem
# Objetivo: Encontrar os alunos com a segunda menor nota.

if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])

    notas = []

    for aluno in students:
        notas.append(aluno[1])

    notas = sorted(list(set(notas)))
    segunda_menor_nota = notas[1]

    nomes_empatados = []

    for aluno in students:
        if aluno[1] == segunda_menor_nota:
            nomes_empatados.append(aluno[0])

    nomes_empatados.sort()

    for nome in nomes_empatados:
        print(nome)