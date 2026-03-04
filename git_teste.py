"""
missão_espacial.py
Viagem até a Lua 
Simulador simples 

"""

#oloco meuuuuuu

Name = input("Digite seu nome completo:  ")

distancia = float(input("Distancia em km da viagem(padrão 384400):  "))

Velocidade = float(input("velocidade em km/h(padrão 28000 km/h):  "))

TempoDaViagemHr = distancia / Velocidade

TempoDaViagemDias = TempoDaViagemHr / 24

TempoDaViagemHr = round(TempoDaViagemHr, 5)

TempoDaViagemDias = round(TempoDaViagemDias, 9),

print(f"\nSaudações astronauta {Name} bem vindo a simulação")
print(f"A viagem tera uma distância de {distancia} ")
print(f"A velocidade média da viagem será de {Velocidade}km/h ")
print(f"O tempo de viagem em horas será de {TempoDaViagemHr} horas ")
print(f"E o tempo da viagem em dias será de {TempoDaViagemDias} Dias ")
print("Boa sorte em sua missão astronauta!")

"""
ababa boboni babanino
"""



