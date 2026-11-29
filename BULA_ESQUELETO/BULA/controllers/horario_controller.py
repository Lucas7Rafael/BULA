from models.horario_model import criar_horario
from utils.arquivos import ler_registros, salvar_registros
from utils.validacoes import validar_hora
from controllers.medicamento_controller import meus_medicamentos

ARQUIVO = "horarios.txt"
CAMPOS = ("id", "usuario_id", "medicamento_id", "hora")


def carregar():
    return ler_registros(ARQUIVO, CAMPOS)


def meus_horarios(usuario):
    meus = []
    for item in carregar():
        if item["usuario_id"] == usuario["id"]:
            meus.append(item)
    return meus


def listar_horarios(usuario):
    horarios = meus_horarios(usuario)
    medicamentos = meus_medicamentos(usuario)
    print("\n--- HORÁRIOS ---")
    if not horarios:
        print("Nenhum horário cadastrado.")
    for horario in horarios:
        nome = "Medicamento removido"
        for medicamento in medicamentos:
            if medicamento["id"] == horario["medicamento_id"]:
                nome = medicamento["nome"]
        print(horario["id"], "-", nome, "às", horario["hora"])


def cadastrar_horario(usuario):
    medicamentos = meus_medicamentos(usuario)
    if not medicamentos:
        print("Cadastre um medicamento primeiro.")
        return

    for item in medicamentos:
        print(item["id"], "-", item["nome"])
    id_medicamento = input("ID do medicamento: ")

    existe = False
    for item in medicamentos:
        if item["id"] == id_medicamento:
            existe = True
    if not existe:
        print("Medicamento não encontrado.")
        return

    hora = input("Horário (HH:MM): ")
    if not validar_hora(hora):
        print("Horário inválido.")
        return

    horarios = carregar()
    novo_id = str(len(horarios) + 1)
    horarios.append(criar_horario(novo_id, usuario["id"], id_medicamento, hora))
    salvar_registros(ARQUIVO, horarios, CAMPOS)
    print("Horário cadastrado!")


def editar_horario(usuario):
    listar_horarios(usuario)
    escolha = input("ID para editar: ")
    horarios = carregar()

    for item in horarios:
        if item["id"] == escolha and item["usuario_id"] == usuario["id"]:
            hora = input("Novo horário (Enter mantém): ")
            if hora:
                if not validar_hora(hora):
                    print("Horário inválido.")
                    return
                item["hora"] = hora
            salvar_registros(ARQUIVO, horarios, CAMPOS)
            print("Horário atualizado!")
            return
    print("Horário não encontrado.")


def excluir_horario(usuario):
    listar_horarios(usuario)
    escolha = input("ID para excluir: ")
    todos = carregar()
    novos = [h for h in todos if not (
        h["id"] == escolha and h["usuario_id"] == usuario["id"]
    )]
    if len(novos) == len(todos):
        print("Horário não encontrado.")
        return
    salvar_registros(ARQUIVO, novos, CAMPOS)
    print("Horário excluído!")


def excluir_horarios_do_medicamento(usuario, id_medicamento):
    todos = carregar()
    novos = [h for h in todos if not (
        h["usuario_id"] == usuario["id"]
        and h["medicamento_id"] == id_medicamento
    )]
    salvar_registros(ARQUIVO, novos, CAMPOS)


def menu_horarios(usuario):
    while True:
        print("\n1 - Cadastrar | 2 - Listar | 3 - Editar | 4 - Excluir | 0 - Voltar")
        opcao = input("Escolha: ")
        if opcao == "1":
            cadastrar_horario(usuario)
        elif opcao == "2":
            listar_horarios(usuario)
        elif opcao == "3":
            editar_horario(usuario)
        elif opcao == "4":
            excluir_horario(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
