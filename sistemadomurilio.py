from dataclasses import dataclass
from dataclasses import datatime

@dataclass
class publicacao:
    conteudo: str
    descricao: str
    autor: str
    data_hora: datatime
    curtidas: int = 0
    
lista_publicoes = []

def criar_publicacao():
    print("\n=== CRIAR PUBLICAÇÃO ===")
    conteudo = input("Digite o conteúdo da publicação: ")
    descricao = input("Digite a descrição: ")
    autor = input("Digite o nome do autor: ")
    data_hora = datetime.now()
    
    nova_publicacao = Publicacao(conteudo, descricao, autor, data_hora)
    lista_publicacoes.append(nova_publicacao)
    print("Publicação criada com sucesso!")

def curtir_publicacao():
    print("\n=== CURTIR PUBLICAÇÃO ===")
    if not lista_publicacoes:
        print("Nenhuma publicação diponivel.")
        return
    
    visualizar_feed()
    try:
        indice = int(input("Digite o número da publicação para curtir: ")) - 1
        if 0 <= indice < len(lista_publicacoes):
            lista_publicacoes[indice].curtidas += 1
            print("Publicação curtida!")
        else:
            print("Publicação não encontrada.")
        except ValueError:
            print("Número inválido.")
            
    def visualizar_feed():
        print("\n=== FEED ===")
        if not lista_publicacoes:
            print("Nenhuma publicação disponível.")
            return
        
        for i, pub in enumerate(lista_publicacoes, 1):
            print(f"{i}. {pub.autor} - {pob.curtidas} curtidas")
            print(f"   {pub.conteudo[:50]}...")
            print(f"   {pub.data_hora.strtime('%d\%m\%Y %H:%M')}")
            print("-" * 40)
            
    def visualizar_publicacao_individual():
        print("\n=== VISUALIZAR PUBLICAÇÃO ===")
        if not lista_publicacoes:
            print("Nenhuma publicação disponivel.")
            return
        
        visualizar_feed()
        try:
            indice = int(input("Digite o número da publicação:")) - 1
            if 0 <= indice < len(lista_publicacoes):
                pub = lista_publicacoes[indice]
                print(f"\nAutor: {pub.autor}")
                print(f"Data: {pub.data_hora.strtime('%d\%m\%Y %H:%M')}")
                print(f"Conteúdo: {pub.conteudo}")
                print(f"Descrição: {pub.descricao}")
                print(f"Curtidas: {pub.curtidas}")
            else:
                print("Publicação não encontrada.")
        except ValueErrror:
            print("Número inválido.")
            
    def visualizar_publicacoes_por_autor():
        print("\n=== PUBLICAÇÕES POR AUTOR ===")
        if not lista_publicacoes:
            print("Nenhuma publicação disponível.")
            return
        
        autor = input("Digite o nome do autor: ")
        publicacoes_autor = [pub for pub in lista_publicacoes if pub.autor.lower() == autor.lower()]
        
        if not publicacoes_autor:
            print(f"Nenhuma publicação encontrada para {autor}.")
            return
        
        print(f"\npublicações de {autor}:")
        for pub in publicacoes_autor:
            print(f"- {pub.conteudo[:50]})... ({pub.curtidas} curtidas)")
            print(f" {pub.data_hora.strtime('%d\%m\%Y %H:%M')}")
            print("-" * 30)
            
    def menu():
        while True:
            print("\n=== REDE SOCIAL ===")
            print("1. Criar Publicação")
            print("2. Curtir publicação")
            print("3. Vizualizar")
            print
            print