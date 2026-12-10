"""
Sistema Clínica Vida+
Cadastro de pacientes e estatísticas básicas.
 
Estruturas de dados:
- Lista (pacientes): armazena todos os pacientes cadastrados.
- Dicionário: cada paciente é um dicionário com as chaves
  'nome', 'idade' e 'telefone'.
"""
 
IDADE_MINIMA = 0
IDADE_MAXIMA = 120
 
 
# ---------------------------------------------------------------------------
# Funções auxiliares (com tratamento de erros)
# ---------------------------------------------------------------------------
def ler_texto(mensagem):
    """Lê um texto não vazio."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Erro: este campo não pode ficar vazio. Tente novamente.")
 
 
def ler_nome(mensagem):
    """Lê um nome que contenha ao menos uma letra e nenhum dígito."""
    while True:
        nome = ler_texto(mensagem)
        if any(c.isdigit() for c in nome):
            print("Erro: o nome não deve conter números. Tente novamente.")
        else:
            return nome
 
 
def ler_idade(mensagem):
    """Lê uma idade inteira dentro de um intervalo válido."""
    while True:
        entrada = input(mensagem).strip()
        try:
            idade = int(entrada)
        except ValueError:
            print("Erro: digite apenas números inteiros para a idade.")
            continue
        if IDADE_MINIMA <= idade <= IDADE_MAXIMA:
            return idade
        print(f"Erro: a idade deve estar entre {IDADE_MINIMA} e {IDADE_MAXIMA}.")
 
 
def ler_telefone(mensagem):
    """Lê um telefone com 10 ou 11 dígitos (DDD + número); aceita formatação."""
    while True:
        telefone = ler_texto(mensagem)
        digitos = "".join(c for c in telefone if c.isdigit())
        if len(digitos) in (10, 11):
            return telefone
        print("Erro: informe o telefone com DDD (10 ou 11 dígitos). "
              "Ex.: (11) 99999-9999")
 
 
# ---------------------------------------------------------------------------
# Funcionalidades do sistema
# ---------------------------------------------------------------------------
def cadastrar_paciente(pacientes):
    """Cadastra um novo paciente na lista."""
    print("\n--- Cadastro de paciente ---")
    paciente = {
        "nome": ler_nome("Nome do paciente: "),
        "idade": ler_idade("Idade: "),
        "telefone": ler_telefone("Telefone: "),
    }
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")
 
 
def exibir_estatisticas(pacientes):
    """Exibe total, idade média, paciente mais novo e mais velho."""
    print("\n--- Estatísticas da clínica ---")
    if not pacientes:
        print("Nenhum paciente cadastrado ainda.")
        return
 
    total = len(pacientes)
    media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])
 
    print(f"Total de pacientes cadastrados: {total}")
    print(f"Idade média dos pacientes: {media:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")
 
 
def exibir_paciente(paciente):
    """Imprime os dados de um paciente."""
    print(f"  Nome:     {paciente['nome']}")
    print(f"  Idade:    {paciente['idade']} anos")
    print(f"  Telefone: {paciente['telefone']}")
 
 
def buscar_paciente(pacientes):
    """Busca pacientes pelo nome (ignora maiúsculas/minúsculas, busca parcial)."""
    print("\n--- Buscar paciente ---")
    if not pacientes:
        print("Nenhum paciente cadastrado ainda.")
        return
 
    termo = ler_texto("Digite o nome (ou parte do nome): ").lower()
    encontrados = [p for p in pacientes if termo in p["nome"].lower()]
 
    if not encontrados:
        print("Nenhum paciente encontrado com esse nome.")
        return
 
    print(f"\n{len(encontrados)} paciente(s) encontrado(s):")
    for paciente in encontrados:
        print("-" * 40)
        exibir_paciente(paciente)
 
 
def listar_pacientes(pacientes):
    """Lista todos os pacientes de forma organizada, em tabela."""
    print("\n--- Pacientes cadastrados ---")
    if not pacientes:
        print("Nenhum paciente cadastrado ainda.")
        return
 
    largura_nome = max(len("Nome"), max(len(p["nome"]) for p in pacientes))
    cabecalho = f"{'Nº':<4}{'Nome':<{largura_nome + 2}}{'Idade':<7}Telefone"
    print(cabecalho)
    print("-" * len(cabecalho))
    for i, p in enumerate(pacientes, start=1):
        print(f"{i:<4}{p['nome']:<{largura_nome + 2}}{p['idade']:<7}{p['telefone']}")
 
 
# ---------------------------------------------------------------------------
# Menu principal
# ---------------------------------------------------------------------------
def exibir_menu():
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")
 
 
def main():
    pacientes = []  # lista de dicionários
 
    while True:
        exibir_menu()
        try:
            opcao = input("Escolha uma opção: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEncerrando o sistema. Até logo!")
            break
 
        try:
            if opcao == "1":
                cadastrar_paciente(pacientes)
            elif opcao == "2":
                exibir_estatisticas(pacientes)
            elif opcao == "3":
                buscar_paciente(pacientes)
            elif opcao == "4":
                listar_pacientes(pacientes)
            elif opcao == "5":
                print("Encerrando o sistema. Até logo!")
                break
            else:
                print("Opção inválida! Escolha um número de 1 a 5.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperação cancelada. Voltando ao menu...")
 
 
if __name__ == "__main__":
    main()
