
from getpass import getpass
from hashlib import sha256

from models.usuario_model import criar_usuario
from utils.arquivos import ler_registros, salvar_registro
from utils.validacoes import (
    validar_nome,
    validar_telefone,
    validar_email,
    validar_senha
)

ARQUIVO = "database/usuarios.txt"


# Gera o ID do usuário
def gerar_id(registros):
    maior_id = 0

    for usuario in registros:
        try:
            numero = int(usuario["id"])

            if numero > maior_id:
                maior_id = numero

        except (KeyError, ValueError):
            continue

    return str(maior_id + 1)


# Cadastra um usuário
def cadastrar_usuario():
    print("\n--- CADASTRO ---")

    nome = input("Nome completo: ").strip()

    while not validar_nome(nome):
        print("Nome inválido.")
        nome = input("Nome completo: ").strip()

    telefone = input("Telefone: ").strip()

    while not validar_telefone(telefone):
        print("Telefone inválido.")
        telefone = input("Telefone: ").strip()

    email = input("E-mail: ").strip().lower()

    while not validar_email(email):
        print("E-mail inválido.")
        email = input("E-mail: ").strip().lower()

    registros = ler_registros(ARQUIVO)

    # Verifica se o e-mail já existe
    email_existe = True

    while email_existe:
        email_existe = False

        for usuario in registros:
            if usuario["email"] == email:
                email_existe = True
                break

        if email_existe:
            print("E-mail já cadastrado.")
            email = input("Digite outro e-mail: ").strip().lower()

            while not validar_email(email):
                print("E-mail inválido.")
                email = input("E-mail: ").strip().lower()

    # Escolha do perfil
    print("\n1 - Usuário")
    print("2 - Cuidador")
    print("3 - Ambos")

    perfil = input("Escolha seu perfil: ").strip()

    while perfil not in ("1", "2", "3"):
        print("Opção inválida.")
        perfil = input("Escolha 1, 2 ou 3: ").strip()

    if perfil == "1":
        perfil = "proprio"
    elif perfil == "2":
        perfil = "cuidador"
    else:
        perfil = "ambos"

    # Criação da senha
    senha = getpass("Crie sua senha: ")

    while not validar_senha(senha):
        print("A senha precisa ter pelo menos 6 caracteres.")
        senha = getpass("Crie sua senha: ")

    confirmar = getpass("Confirme sua senha: ")

    while senha != confirmar:
        print("As senhas não coincidem.")
        senha = getpass("Digite sua senha novamente: ")
        confirmar = getpass("Confirme sua senha: ")

    # Criptografa a senha
    senha_hash = sha256(senha.encode("utf-8")).hexdigest()

    # Cria o usuário
    usuario = criar_usuario(
        gerar_id(registros),
        nome,
        telefone,
        email,
        senha_hash,
        perfil
    )

    # Salva no arquivo
    salvar_registro(ARQUIVO, usuario)

    print("\nUsuário cadastrado com sucesso!")


# Faz o login
def autenticar_usuario():
    print("\n--- LOGIN ---")

    email = input("E-mail: ").strip().lower()
    senha = getpass("Senha: ")

    senha_hash = sha256(senha.encode("utf-8")).hexdigest()

    usuarios = ler_registros(ARQUIVO)

    for usuario in usuarios:
        if usuario["email"] == email:
            if usuario["senha_hash"] == senha_hash:
                print("Login realizado com sucesso!")
                return usuario

    print("E-mail ou senha incorretos.")
    return None


# Mostra os usuários cadastrados
def listar_usuarios():
    usuarios = ler_registros(ARQUIVO)

    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    for usuario in usuarios:
        print("ID:", usuario["id"])
        print("Nome:", usuario["nome"])
        print("Perfil:", usuario["perfil"])
        print("--------------------")
