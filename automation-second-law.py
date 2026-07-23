import time
print(""""
      LEI FUNDAMENTAL DA DINÂMICA
      [F] Calcular Força
      [M] Calcular Massa
      [A] Calcular Aceleração

""")
time.sleep(1)
print("Bem vindo ao software da lei fundamental da Dinâmica!")
time.sleep(1.5)
print("Este codigo foi feito para facilitar seus calculos e lógica.")
time.sleep(1)
print('vamos começar ja!')
time.sleep(0.9)
while True:
    def calc_forca_resultante(massa, aceleracao):
        return( massa * aceleracao)
    def calc_massa(forca, aceleracao):
        return(forca / aceleracao)
    def calc_aceleracao(forca, massa):
        return(forca / massa)
    gd = input("grandeza desejada: ") .lower()
    if gd == "f":
        m = float(input("massa: "))
        a = float(input('aceleracao: ').strip())
        print(f"força resultante = {calc_forca_resultante(m, a)}")
    elif gd == "m":
        f = float(input("forca: ").strip())
        a = float(input('aceleracao: ').strip())
        print(f"masssa = {calc_massa(f, a)}")
    elif gd == "a":
        f = float(input("forca: ").strip())
        m = float(input("massa: ").strip())
        print(f"aceleração = {calc_aceleracao(f, m)}")
    else:
        print("Erro! Verifique novamente a grandeza desejada.")
    continuar = input("Deseja continuar suas contas?  ") .upper()
    if continuar == "S":
            print('Continuando...')
            time.sleep(0.5)
    else:
            print("Encerrando o sistema.")
            break

    
    
