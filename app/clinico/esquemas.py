

from app.models import AREAS

SINO = ["SI", "NO"]

PATOLOGICOS = [
    "Alergias", "Diabetes", "Hipertensión", "Chagas", "Discrasias sanguíneas", "Epilepsias",
    "Asma", "Tuberculosis", "Hepatitis", "Enfermedad renal", "Cardiopatías", "ITS", "CA",
    "Enfermedades gástricas", "Trastornos psicológicos", "Anemia", "Traumatismos", "VIH",
]

PREGUNTAS_MEDICAS = [
    "¿Está usted bajo algún tratamiento médico?",
    "¿Toma actualmente algún medicamento?",
    "¿Sangra excesivamente al cortarse?",
    "¿Le han realizado alguna intervención quirúrgica?",
    "¿Ha recibido transfusión sanguínea?",
    "¿Ha consumido o consume drogas?",
]

ATM_FILAS = [
    "Lateralidad", "Apertura", "Chasquidos", "Crepitación", "Desviación a la apertura o cierre",
    "Dificultad para abrir la boca", "Fatiga o dolor muscular", "Dolor a la apertura o movimientos laterales",
]

GLANDULAS = ["Glándula parótida", "Glándula submaxilar", "Glándula sublingual", "Glándulas accesorias"]

HISTORIA = [
    {"id": "motivo", "n": "2", "titulo": "Motivo de consulta", "campos": [
        {"k": "motivo", "l": "Motivo de consulta (palabras del paciente)", "t": "textarea", "w": 4},
    ]},
    {"id": "enfermedad", "n": "3", "titulo": "Historia de la enfermedad actual", "campos": [
        {"k": "enfermedad_actual", "l": "Descripción", "t": "textarea", "w": 4},
    ]},
    {"id": "patologicos", "n": "4", "titulo": "Antecedentes patológicos (personal y familiar)", "campos": [
        {"k": "ap", "l": "Antecedentes", "t": "patologicos", "filas": PATOLOGICOS},
        {"k": "ap_otros", "l": "Otros", "t": "text", "w": 4},
        {"k": "preguntas", "l": "Preguntas generales", "t": "sino", "filas": PREGUNTAS_MEDICAS},
        {"k": "ultimo_examen", "l": "Fecha de su último examen médico", "t": "date", "w": 2},
    ]},
    {"id": "no_patologicos", "n": "5", "titulo": "Antecedentes no patológicos", "campos": [
        {"k": "respirador_bucal", "l": "Respirador bucal", "t": "text", "w": 2},
        {"k": "consumo_citricos", "l": "Consumo de cítricos", "t": "text", "w": 2},
        {"k": "muerde_labios", "l": "Muerde labios o uñas", "t": "text", "w": 2},
        {"k": "muerde_objetos", "l": "Muerde objetos", "t": "text", "w": 2},
        {"k": "fuma", "l": "¿Fuma? ¿Cuánto?", "t": "text", "w": 2},
        {"k": "alcohol", "l": "¿Bebe alcohol?", "t": "text", "w": 2},
        {"k": "dieta", "l": "Dieta", "t": "checks", "w": 4, "o": [
            "Balanceada", "Hipercalórica", "Hipocalórica", "Hiperproteica", "Hipoproteica",
            "Hiperfibrosa", "Baja en fibra", "Hiperlipídica", "Hipolipídica"]},
        {"k": "np_otros", "l": "Otros", "t": "text", "w": 4},
    ]},
    {"id": "fisico", "n": "6", "titulo": "Examen físico general", "campos": [
        {"k": "estado_salud", "l": "¿Cómo considera su estado de salud?", "t": "radio", "o": ["Bueno", "Regular", "Malo"], "w": 2},
        {"k": "estado_nutricional", "l": "Estado nutricional", "t": "radio", "o": ["Normal", "Sobrepeso", "Desnutrición"], "w": 2},
        {"k": "hidratacion", "l": "Estado de hidratación", "t": "radio", "o": ["Normohidratación", "Deshidratación", "Sobrehidratación"], "w": 4},
        {"k": "actitud", "l": "Actitud y posición", "t": "text", "w": 2},
        {"k": "memoria", "l": "Memoria", "t": "text", "w": 2},
        {"k": "orientacion", "l": "Orientación", "t": "text", "w": 2},
        {"k": "peso", "l": "Peso", "t": "num", "u": "kg", "w": 1},
        {"k": "talla", "l": "Talla", "t": "num", "u": "m", "w": 1},
    ]},
    {"id": "vitales", "n": "6.1", "titulo": "Signos vitales", "campos": [
        {"k": "temperatura", "l": "Temperatura", "t": "num", "u": "°C", "w": 1},
        {"k": "pulso", "l": "Pulso", "t": "num", "u": "por min", "w": 1},
        {"k": "presion", "l": "Presión arterial", "t": "text", "u": "mmHg", "w": 1},
        {"k": "fr", "l": "Frecuencia respiratoria", "t": "num", "u": "c/min", "w": 1},
    ]},
    {"id": "cabeza", "n": "6.2", "titulo": "Examen físico de cabeza y cuello", "campos": [
        {"k": "craneo", "l": "Cráneo", "t": "text", "w": 2},
        {"k": "cara", "l": "Cara", "t": "text", "w": 2},
        {"k": "perfil", "l": "Perfil", "t": "radio", "o": ["Cóncavo", "Convexo", "Recto"], "w": 4},
        {"k": "ojos", "l": "Ojos", "t": "text", "w": 2},
        {"k": "nariz", "l": "Nariz", "t": "text", "w": 2},
        {"k": "labios", "l": "Labios", "t": "text", "w": 2},
        {"k": "oidos", "l": "Oídos", "t": "text", "w": 2},
        {"k": "cuello", "l": "Cuello", "t": "text", "w": 2},
        {"k": "ganglios", "l": "Ganglios linfáticos", "t": "text", "w": 2},
        {"k": "atm", "l": "Articulación temporomandibular (ATM)", "t": "sino", "filas": ATM_FILAS},
    ]},
    {"id": "gineco", "n": "7", "titulo": "Antecedentes ginecológicos", "solo": "F", "campos": [
        {"k": "embarazo", "l": "¿Existe la posibilidad de que esté embarazada?", "t": "radio", "o": SINO, "w": 2},
        {"k": "meses", "l": "¿Cuántos meses?", "t": "text", "w": 2},
        {"k": "anticonceptivos", "l": "¿Toma actualmente pastillas anticonceptivas?", "t": "radio", "o": SINO, "w": 2},
        {"k": "amamantando", "l": "¿Amamantando?", "t": "radio", "o": SINO, "w": 2},
        {"k": "fum", "l": "FUM (fecha de última menstruación)", "t": "date", "w": 2},
    ]},
    {"id": "odontologicos", "n": "8", "titulo": "Antecedentes odontológicos", "campos": [
        {"k": "higiene", "l": "Grado de higiene oral", "t": "radio", "o": ["Bueno", "Regular", "Malo"], "w": 2},
        {"k": "alergia_anestesia", "l": "Alergia a la anestesia", "t": "radio", "o": SINO, "w": 2},
        {"k": "reaccion", "l": "¿Cómo fue la reacción?", "t": "text", "w": 4},
        {"k": "protesis", "l": "Portador de prótesis", "t": "checks", "o": ["Fija", "Removible"], "w": 2},
        {"k": "estado_protesis", "l": "Estado de la prótesis", "t": "text", "w": 2},
        {"k": "patologia_protesis", "l": "Patología asociada a la prótesis", "t": "text", "w": 4},
        {"k": "ultima_atencion", "l": "Fecha de la última atención odontológica", "t": "date", "w": 2},
        {"k": "ultima_motivo", "l": "Motivo", "t": "text", "w": 2},
    ]},
    {"id": "estomatologico", "n": "9", "titulo": "Examen estomatológico", "campos": [
        {"k": "vestibulo", "l": "Vestíbulo (frenillos)", "t": "text", "w": 4},
        {"k": "mucosa_yugal", "l": "Mucosa yugal", "t": "text", "w": 4},
        {"k": "paladar_duro", "l": "Paladar duro", "t": "text", "w": 2},
        {"k": "paladar_blando", "l": "Paladar blando", "t": "text", "w": 2},
        {"k": "lengua", "l": "Lengua", "t": "text", "w": 2},
        {"k": "piso_boca", "l": "Piso de la boca", "t": "text", "w": 2},
        {"k": "orofaringe", "l": "Orofaringe", "t": "text", "w": 4},
    ] + [
        {"k": "gl_" + str(i), "l": g, "t": "radio", "o": ["Permeable", "No permeable"], "w": 2}
        for i, g in enumerate(GLANDULAS)
    ]},
    {"id": "diagnostico", "n": "11", "titulo": "Diagnóstico y plan", "campos": [
        {"k": "diagnostico", "l": "Diagnóstico presuntivo", "t": "textarea", "w": 4},
        {"k": "plan", "l": "Plan de tratamiento propuesto", "t": "textarea", "w": 4},
        {"k": "derivacion", "l": "Área(s) derivada(s)", "t": "checks", "o": AREAS[1:], "w": 4},
    ]},
]

FICHA = [
    {"id": "consulta", "titulo": "Motivo de la consulta", "campos": [
        {"k": "motivo", "l": "Motivo de la consulta", "t": "textarea", "w": 4},
        {"k": "enfermedad_actual", "l": "Historia de la enfermedad actual", "t": "textarea", "w": 4},
        {"k": "antecedentes", "l": "Antecedentes patológicos personales", "t": "text", "w": 4},
    ]},
    {"id": "general", "titulo": "Estado físico general y signos vitales", "campos": [
        {"k": "estado_fisico", "l": "Estado físico general", "t": "radio", "o": ["Bueno", "Regular", "Malo"], "w": 3},
        {"k": "peso", "l": "Peso", "t": "num", "u": "kg", "w": 1},
        {"k": "temperatura", "l": "Temperatura", "t": "num", "u": "°C", "w": 1},
        {"k": "pulso", "l": "Pulso", "t": "num", "u": "por min", "w": 1},
        {"k": "presion", "l": "P.A.", "t": "text", "u": "mmHg", "w": 1},
        {"k": "fr", "l": "F.R.", "t": "num", "u": "c/min", "w": 1},
    ]},
    {"id": "extraoral", "titulo": "Examen extraoral", "campos": [
        {"k": "asimetria", "l": "Asimetría facial", "t": "radio", "o": SINO, "w": 1},
        {"k": "cambio_color", "l": "Cambio de color", "t": "radio", "o": SINO, "w": 1},
        {"k": "abultamiento", "l": "Abultamiento", "t": "radio", "o": SINO, "w": 2},
        {"k": "ganglios", "l": "Ganglios cervicales", "t": "radio", "o": ["No palpables", "Palpables"], "w": 2},
        {"k": "ganglios_obs", "l": "Observación", "t": "text", "w": 2},
    ]},
    {"id": "intraoral", "titulo": "ATM y examen intraoral", "campos": [
        {"k": "atm_ruidos", "l": "ATM · Ruidos articulares", "t": "radio", "o": SINO, "w": 1},
        {"k": "atm_tipo", "l": "Tipo", "t": "radio", "o": ["Unilaterales", "Bilaterales"], "w": 1},
        {"k": "atm_obs", "l": "Observación ATM", "t": "text", "w": 2},
        {"k": "mucosa_bucal", "l": "Mucosa bucal", "t": "radio", "o": ["Sin alteraciones aparentes", "Con alteraciones"], "w": 2},
        {"k": "mucosa_bucal_obs", "l": "Observación", "t": "text", "w": 2},
        {"k": "mucosa_gingival", "l": "Mucosa gingival", "t": "radio", "o": ["Sin alteraciones aparentes", "Con alteraciones"], "w": 2},
        {"k": "mucosa_gingival_obs", "l": "Observación", "t": "text", "w": 2},
        {"k": "calculos", "l": "Cálculos", "t": "radio", "o": SINO, "w": 4},
    ]},
    {"id": "diagnostico", "titulo": "Diagnóstico y derivación", "campos": [
        {"k": "piezas", "l": "Pieza(s) dental(es)", "t": "text", "w": 4},
        {"k": "diagnostico", "l": "Diagnóstico(s) presuntivo(s)", "t": "textarea", "w": 4},
        {"k": "area_derivada", "l": "Área(s) derivada(s)", "t": "checks", "o": AREAS[1:], "w": 4},
        {"k": "examen_complementario", "l": "Examen complementario requerido", "t": "text", "w": 4},
    ]},
]


def leer_formulario(esquema, form):
   
    datos = {}
    for sec in esquema:
        for c in sec["campos"]:
            k, t = c["k"], c["t"]
            if t == "checks":
                datos[k] = form.getlist(f"f_{k}")
            elif t in ("sino", "patologicos"):
                filas = {}
                for i, _ in enumerate(c["filas"]):
                    fila = {"sn": form.get(f"f_{k}_{i}_sn", ""), "obs": form.get(f"f_{k}_{i}_obs", "").strip()}
                    if t == "patologicos":
                        fila["fam"] = form.get(f"f_{k}_{i}_fam", "").strip()
                    filas[str(i)] = fila
                datos[k] = filas
            else:
                datos[k] = form.get(f"f_{k}", "").strip()
    return datos


def completitud(esquema, datos):
  
    total = llenos = 0
    for sec in esquema:
        for c in sec["campos"]:
            total += 1
            v = (datos or {}).get(c["k"])
            if isinstance(v, dict):
                if any(f.get("sn") for f in v.values()):
                    llenos += 1
            elif v:
                llenos += 1
    return int(100 * llenos / total) if total else 0
