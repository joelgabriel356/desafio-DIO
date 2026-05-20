# Desafio: Níveis de Personagem
nome = input("Qual o nome do personagem? ")
xp = int(input("Quantos pontos de experiência o personagem tem? "))
if xp <= 1000:
    print("O herói", nome, "está no nível ferro")
elif xp >= 1001 and xp <= 2000:
    print("O herói", nome, "está no nível bronze")
elif xp >= 2001 and xp <= 5000:
    print("O herói", nome, "está no nível prata")
elif xp >= 5001 and xp <= 7000:
    print("O herói", nome, "está no nível ouro")
elif xp >= 7001 and xp <= 8000:
    print("O herói", nome, "está no nível platina")
elif xp >= 8001 and xp <= 9000:
    print("O herói", nome, "está no nível ascendente")
elif xp >= 9001 and xp <= 10000:
    print("O herói", nome, "está no nível imortal")
elif xp >= 10001:
    print("O herói", nome, "está no nível radiante")
