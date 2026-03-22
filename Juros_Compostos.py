import subprocess # Biblioteca usada para executar comandos do sistema operacional
import math # Importei toda biblioteca math
import datetime # Importei toda biblioteca datetime

def formata_valor(valor):
    return f"R$ {valor:_.2f}".replace('.',',').replace('_','.')

subprocess.run('cls', shell=True) # cls limpa o terminal

try:

    c = float(input("Capital inicial: ")) # Solicitei um valor flutuante ao usúario
    i = float(input("Taxa de juros mensal (em %): ")) # Solicitei um valor flutuante ao usúario
    n = int(input("Número de meses: ")) # Solicitei um valor inteiro ao usúario, lembresse alguns problemas irão exigir mais de um tipo de variável, aqui um número inteiro, pois meses não são numeros decimais


    from math import pow #Sintaxe para importar uma ferramenta específica de uma biblioteca, 
    # Importa apenas a função pow da biblioteca math
    # pow é usada para calcular potência (exponenciação)

    m = c * math.pow((1 + i/100),n) # criei uma váriavel e utilizei a biblioteca math com a ferramenta pow e dei continuidade a formula, utilizei a virgula para separar os parametros da função, pois com a biblioteca pow não precisei utilizar **

    from datetime import datetime, timedelta # Aqui utlizei duas ferramentas de uma mesma biblioteca, por isso utilizamos a virula, datetiem "Data e Hora" Time delta "permite que eu some ou subtraia datas"

    Aplicação = datetime.today()  # Criei uma variável que recebe a data atual usando datetime.today()
    Vencimento = Aplicação + timedelta(days=n*30) # Criei outra variavel e utilizei a ferramenta timedelta especificando que a data da var n seria multiplicada por 30
    # timedelta soma dias à data atual
    # multipliquei n por 30 para transformar meses em dias
except ValueError:  
    print("Valor incorreto! Tente Novamente ")

else:
    
    print("\n") #Print vazio e um \n quebra uma linha sem precisar de caracteres
    print("Resumo do investimento \n ")
    print(f"Capital Inicial: {formata_valor(c)}")
    print(f"Taxa de Juros Mensal: {i}%")
    print(f"Período: {n} meses \n")
    print(f"Montante Final: R$ {formata_valor(m)} \n" ) # {m:.2f} especifiquei que quero apenas 2 casas após o .
    print("Datas \n")
    print(f"Aplicação: {Aplicação.strftime('%d/%m/%Y')}") # strftime utilizei para especificar a ordem da data que queria, "string format time"
    print(f"Vencimento: {Vencimento.strftime('%d/%m/%Y')}")
    
    
    
input('\n Enter para Continuar...')