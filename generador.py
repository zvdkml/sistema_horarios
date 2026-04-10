def generar_horario_inteligente(cursos, docentes):
    horario = []
    conflictos = []

    ocupados = set()

    for _, curso in cursos.iterrows():
        nombre_curso = curso["Curso"]
        horas = int(curso["Horas"])
        aula = curso["Aula"]

        

        # Filtrar docentes que enseñan ese curso
        posibles = docentes[
            docentes["Curso"].str.lower().str.strip() ==
            nombre_curso.lower().strip()
        ]
        print("Curso:", nombre_curso)
        print("Docentes encontrados:", len(posibles))

        asignado = 0

        for _, doc in posibles.iterrows():
            docente = doc["Docente"]
            dia = doc["Día"]
            hora = doc["Hora"]

            clave_doc = (docente, dia, hora)
            clave_aula = (aula, dia, hora)

            # Evitar cruces
            if clave_doc in ocupados or clave_aula in ocupados:
                continue

            horario.append({
                "Curso": nombre_curso,
                "Docente": docente,
                "Aula": aula,
                "Día": dia,
                "Hora": hora
            })

            ocupados.add(clave_doc)
            ocupados.add(clave_aula)

            asignado += 1

            if asignado >= horas:
                break

        if asignado < horas:
            conflictos.append(f"No se pudo completar {nombre_curso}")

    return horario, conflictos