# Nova funcionalidade: cálculo simples de média

def calcular_media(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)


if __name__ == '__main__':
    valores = [8, 7, 9]
    print(f'Média: {calcular_media(valores):.1f}')
