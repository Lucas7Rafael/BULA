from controllers.usuario_controller import cadastrar_usuario, entrar
from controllers.medicamento_controller import menu_medicamentos
from controllers.horario_controller import menu_horarios
from controllers.notificacao_controller import mostrar_lembretes
from utils.arquivos import preparar_arquivos


def menu_principal(usuario):
    while True:
        print("\n1 - Medicamentos | 2 - Horários | 3 - Lembretes | 0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            menu_medicamentos(usuario)
        elif opcao == "2":
            menu_horarios(usuario)
        elif opcao == "3":
            mostrar_lembretes(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def main():
    preparar_arquivos()
    while True:
        print("\n--- BULA ---")
        print("1 - Cadastrar | 2 - Entrar | 0 - Encerrar")
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            usuario = entrar()
            if usuario:
                menu_principal(usuario)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
from controllers.usuario_controller import cadastrar_usuario, entrar
from controllers.medicamento_controller import menu_medicamentos
from controllers.horario_controller import menu_horarios
from controllers.notificacao_controller import mostrar_lembretes
from utils.arquivos import preparar_arquivos


def menu_principal(usuario):
    while True:
        print("\n1 - Medicamentos | 2 - Horários | 3 - Lembretes | 0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            menu_medicamentos(usuario)
        elif opcao == "2":
            menu_horarios(usuario)
        elif opcao == "3":
            mostrar_lembretes(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def main():
    preparar_arquivos()
    while True:
        print("\n--- BULA ---")
        print("1 - Cadastrar | 2 - Entrar | 0 - Encerrar")
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            usuario = entrar()
            if usuario:
                menu_principal(usuario)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
