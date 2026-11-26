values = []

while True:

    choices = input('[i]nsert, [d]elete, [l]ist: ').upper()

    if choices == 'I':
            insert = input('value: ')
            values.append(insert)

    elif choices == 'D':
        delet = input('choose an index to delete: ')
        if delet in values:
            values.remove(delet)
        else:
            print('no is possible to delete')

    elif choices == 'L':
        if values:
            for indice, valor in enumerate(values):
                print(indice, valor)
        else:
            print('nothing to list')
