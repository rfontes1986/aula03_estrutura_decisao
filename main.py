#distancia_do_gol = 20

#if distancia_do_gol < 18:
    #print("Entrou na área. Perigo de gol!")

#forca_do_chute = 87
#reflexo_goleiro = 60

#if forca_do_chute < reflexo_goleiro:
    #print("Gol!")
#else:
    #print("Defesa do goleiro!")

gravidade_da_falta = "moderada"

if gravidade_da_falta == "leve":
    print("Só advertência.")
elif gravidade_da_falta == "moderada":
    print("Cartão amarelo.")
else:
    print("Cartão vermelho.")