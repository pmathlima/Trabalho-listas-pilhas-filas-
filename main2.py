# Alunos: Ponciano Matheus Rodrigues de Lima
# Disciplina: Estrutura de Dados

from collections import deque

def gerenciar_danceteria(fila_chegada):
    # Filas de sobressalentes para manter a ordem de chegada
    homens_esperando = deque()
    mulheres_esperando = deque()

    for nome, sexo in fila_chegada:
        if sexo == 'H':
            # Se tem mulher esperando, forma par com a primeira da fila
            if mulheres_esperando:
                parceira = mulheres_esperando.popleft()
                print(f"Par: {parceira} e {nome}")
            else:
                homens_esperando.append(nome)

        elif sexo == 'M':
            # Se tem homem esperando, forma par com o primeiro da fila
            if homens_esperando:
                parceiro = homens_esperando.popleft()
                print(f"Par: {nome} e {parceiro}")
            else:
                mulheres_esperando.append(nome)

    print("-" * 35)

    # Verifica quem sobrou sem par no final
    if homens_esperando:
        qtd = len(homens_esperando)
        texto = "homem espera" if qtd == 1 else "homens esperam"
        print(f"{qtd} {texto} para dançar ({', '.join(homens_esperando)})")

    if mulheres_esperando:
        qtd = len(mulheres_esperando)
        texto = "mulher espera" if qtd == 1 else "mulheres esperam"
        print(f"{qtd} {texto} para dançar ({', '.join(mulheres_esperando)})")

    if not homens_esperando and not mulheres_esperando:
        print("Ninguem ficou esperando para dançar.")


# Exemplo exato da imagem do enunciado
if __name__ == "__main__":
    chegadas = [
        ("Joana", "M"),
        ("Francisco", "H"),
        ("João", "H"),
        ("Samuel", "H"),
        ("Maria", "M"),
        ("Davi", "H"),
        ("Christiano", "H"),
        ("Beatriz", "M")
    ]

    gerenciar_danceteria(chegadas)