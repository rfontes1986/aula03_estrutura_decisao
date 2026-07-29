#distancia_do_gol = 20

#if distancia_do_gol < 18:
    #print("Entrou na área. Perigo de gol!")

#forca_do_chute = 87
#reflexo_goleiro = 60

#if forca_do_chute < reflexo_goleiro:
    #print("Gol!")
#else:
    #print("Defesa do goleiro!")

#gravidade_da_falta = "moderada"

#if gravidade_da_falta == "leve":
    #"print("Só advertência.")
#elif gravidade_da_falta == "moderada":
    #print("Cartão amarelo.")
#else:
    #print("Cartão vermelho.")

# saldo_flamengo = 2
# saldo_vasco = 1

# if saldo_flamengo > saldo_vasco:
#     print("Flamengo classificado")
# elif saldo_flamengo < saldo_vasco:
#     print("Vasco classificado")
# elif saldo_flamengo == saldo_vasco:
#     print("Passe para o próximo critério de desempate.")
# elif saldo_flamengo == 0 and saldo_vasco == 0:
#     print("Fluminense classificado.")
# else:
#     print("Vasco classificado.")

# Cenario: Decisão do VAR

# teve_gol = True
# revisao_do_var = "mao" #legal, impedido, mao, falta

# if teve_gol:
#     print ("Gol confirmado!")

#     if revisao_do_var == "legal":
#         print("Gol confirmado pelo VAR!")
#     else:
#         print("Gol anulado pelo VAR!")
# else:
#     print("Não teve gol")

# if teve_gol and revisao_do_var == "legal":
#     print("Gol confirmado pelo VAR!")
# else:
#     print("Gol anulado pelo VAR!")

# pontos = 6
# saldo_gols = 4
# jogo_direto_contra_lider = True
# gols_marcados = 7

# if pontos >=7 and saldo_gols > 3:
#     print("Já está na liderança!")
# elif pontos == 6 and jogo_direto_contra_lider and saldo_gols >= 3:
#     print("Pode assumir a liderança se vencer o jogo direto!")
# elif pontos == 6 and saldo_gols < 3 and gols_marcados < 5:
#     print("Precisa ganhar e torcer!")

revisao_do_var_novo = "impedido"
match revisao_do_var_novo:
    case "legal":
        print("Gol confirmado pelo VAR!")
    case "impedido":
        print("Gol anulado pelo VAR!")
    case "mao":
        print("Gol anulado pelo VAR!")
    case "falta":
        print("Gol anulado pelo VAR!")
    case _:
        print("Gol confirmado pelo VAR!")