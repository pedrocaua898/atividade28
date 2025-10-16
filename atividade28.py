# Um sistema de monitoramento deve ler a temperatura de um servidor e classificar assim:
#  até 60°C → “Normal”; entre 61°C e 80°C → “Atenção”;
#  acima de 80°C → “Crítico — risco de superaquecimento!”.

import random

temperatura = random.randint(1, 100)

print(f"A temperatura do sistema atual é {temperatura}.")

if temperatura <= 60:
    print("Temperatura normal.")

elif temperatura > 60:
    print("Atenção! Servidor muio quente. ")

elif temperatura > 80:
    print("Situação Crítica! Desligar servidor imediatamente. ")