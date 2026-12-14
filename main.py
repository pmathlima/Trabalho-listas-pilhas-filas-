# Alunos: Ponciano Matheus Rodrigues de Lima
# Disciplina: Estrutura de Dados

class Pilha:
    def __init__(self):
        self.itens = []

    # Verifica se a pilha esta vazia
    def esta_vazia(self):
        return len(self.itens) == 0

    # Insere um elemento no topo da pilha
    def empilhar(self, item):
        self.itens.append(item)

    # Remove e retorna o elemento do topo da pilha
    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None

    # Retorna o elemento que esta no topo sem remover
    def topo(self):
        if not self.esta_vazia():
            return self.itens[-1]
        return None


def eh_palindromo(texto):
    # Strings vazias ou de tamanho 1 ja sao palindromos pela definicao
    if len(texto) <= 1:
        return True

    pilha = Pilha()

    # Empilha cada caractere da string original
    for char in texto:
        pilha.empilhar(char)

    # Desempilha comparando com a ordem original
    for char in texto:
        if char != pilha.desempilhar():
            return False

    return True


# Testando com os exemplos do enunciado e entrada do usuario
if __name__ == "__main__":
    entrada = input("Digite uma palavra ou sequencia: ")

    # Exemplo rapido mostrando o uso do metodo topo()
    p_teste = Pilha()
    for c in entrada:
        p_teste.empilhar(c)
    if not p_teste.esta_vazia():
        print(f"Ultimo caractere inserido (topo): '{p_teste.topo()}'")

    if eh_palindromo(entrada):
        print("Verdadeiro")
    else:
        print("Falso")