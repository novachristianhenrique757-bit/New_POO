class Usuario:
    def __init__(self):
        self.nome = None
        self.idade = None

    def pegar_nome(self):
        while True:
            nome = input("Digite seu nome ").strip()

            if not nome:
                print("Não pode deizar espaços vazios.\n")
                continue

            if nome.isdigit():
                print("Não deve usar numeros.\n")
                continue
            
            self.nome = nome
            print(f"Seu nome foi registrado.\n")
            break 

    def pegar_idade(self):
        while True: 
            idade = input("Quantos anos você tem? ")

            try:
                idade_num = int(idade)
                
                if idade_num <= 0:
                     print("Apenas numeros positivos\n")
                     continue

                self.idade = idade_num
                print(f"Sua idade foi registrada.\n")
                break 

            except ValueError:
                print("Você não apresentou numeros.\n")

novo_usuario = Usuario()

novo_usuario.pegar_nome()
novo_usuario.pegar_idade()

print("Cadastro realizado!!")
print(f"Seu nome é: {novo_usuario.nome}")
print(f"Sua idade é: {novo_usuario.idade}")