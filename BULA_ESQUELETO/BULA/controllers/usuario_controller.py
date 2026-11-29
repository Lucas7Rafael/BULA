from getpass import getpass
from models.usuario_model import criar_usuario
from utils.arquivos import ler_registros, salvar_registros
from utils.validacoes import validar_email

ARQUIVO = "usuarios.txt"
CAMPOS = ("id", "nome", "email", "senha", "perfil")


def cadastrar_usuario():
    usuarios = ler_registros(ARQUIVO, CAMPOS)
    print("\n--- CADASTRO ---")
    nome = input("Nome: ").strip()
    email = input("E-mail: ").strip().lower()

    if not nome or not validar_email(email):
        print("Nome ou e-mail inválido.")
        return

    for usuario in usuarios:
        if usuario["email"] == email:
            print("E-mail já cadastrado.")
            return

    print("1 - Usuário | 2 - Cuidador | 3 - Ambos")
    perfil = input("Perfil: ")
    perfis = {"1": "usuário", "2": "cuidador", "3": "ambos"}

    if perfil not in perfis:
        print("Perfil inválido.")
        return

    senha = getpass("Senha (mínimo 6 caracteres): ")
    if len(senha) < 6:
        print("Senha muito curta.")
        return

    usuario = criar_usuario(
        str(len(usuarios) + 1), nome, email, senha, perfis[perfil]
    )
    usuarios.append(usuario)
    salvar_registros(ARQUIVO, usuarios, CAMPOS)
    print("Cadastro realizado!")


def entrar():
    print("\n--- LOGIN ---")
    email = input("E-mail: ").strip().lower()
    senha = getpass("Senha: ")

    for usuario in ler_registros(ARQUIVO, CAMPOS):
        if usuario["email"] == email and usuario["senha"] == senha:
            print("Login realizado!")
            return usuario

    print("E-mail ou senha incorretos.")
    return None
