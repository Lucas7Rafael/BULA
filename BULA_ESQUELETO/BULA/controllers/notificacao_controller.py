from controllers.horario_controller import meus_horarios
from controllers.medicamento_controller import meus_medicamentos


def mostrar_lembretes(usuario):
    horarios = meus_horarios(usuario)
    medicamentos = meus_medicamentos(usuario)
    print("\n--- LEMBRETES ---")

    if not horarios:
        print("Nenhum horário cadastrado.")
        return

    horarios.sort(key=lambda item: item["hora"])
    for horario in horarios:
        nome = "Medicamento"
        for item in medicamentos:
            if item["id"] == horario["medicamento_id"]:
                nome = item["nome"]
        print(horario["hora"], "- Hora de tomar:", nome)
