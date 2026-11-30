string = 'ABCD'
lista = ['Maria', 'Helena', 1, 2, 3, 'Eduarda']
tupla = 'Python', 'é', 'legal'

salas = [
    # 0        1
    ['Maria', 'Helena', ], # 0
    # 0
    ['Elaine', ], # 1
    # -       1     2
    ['Luiz', 'João', 'Eduarda', ], # 2
]

# print(*lista)
# print(*string)
# print(*tupla)

print(*salas, sep='\n')