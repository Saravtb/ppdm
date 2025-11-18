# Cores ANSI
RESET = "\033[0m"
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AZUL = "\033[94m"
AMARELO = "\033[93m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"

class Estudante:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_notas(self):
        print(f"\n{AZUL}{NEGRITO}Digite as 4 notas bimestrais de {self.nome}:{RESET}")
        for i in range(4):
            while True:
                try:
                    nota = float(input(f"{CINZA}Nota {i+1}:{RESET} "))
                    if 0 <= nota <= 10:
                        self.notas.append(nota)
                        print(f"{VERDE}Nota adicionada!{RESET}")
                        break
                    else:
                        print(f"{VERMELHO}Erro: a nota deve estar entre 0 e 10.{RESET}")
                except ValueError:
                    print(f"{VERMELHO}Erro: digite um número válido.{RESET}")

    def calcular_media(self):
        return sum(self.notas) / len(self.notas)

    def mostrar_informacoes(self):
        media = self.calcular_media()

        print(f"\n{AMARELO}{NEGRITO}===== Boletim do Estudante ====={RESET}")
        print(f"{AZUL}Nome:{RESET} {self.nome}")
        print(f"{AZUL}Notas:{RESET} {self.notas}")

        if media >= 7:
            cor_media = VERDE
        else:
            cor_media = VERMELHO

        print(f"{AZUL}Média final:{RESET} {cor_media}{media:.2f}{RESET}")
        print(f"{AMARELO}{NEGRITO}===============================\n{RESET}")


# ------------------------------
# Programa principal
# ------------------------------

def main():
    alunos = []

    print(f"{NEGRITO}{AMARELO}=== Cadastro de Estudantes ==={RESET}")

    while True:
        nome = input(f"\n{AZUL}Digite o nome do estudante:{RESET} ")
        aluno = Estudante(nome)
        aluno.adicionar_notas()
        alunos.append(aluno)

        op = input(f"{CINZA}Deseja cadastrar outro estudante? (s/n): {RESET}").strip().lower()
        if op != 's':
            break

    print(f"\n{NEGRITO}{AMARELO}======= RESULTADOS ======={RESET}")
    for aluno in alunos:
        aluno.mostrar_informacoes()


main()
