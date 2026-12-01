
from datetime import date, timedelta, datetime

import click
from flask.cli import with_appcontext

from app.extensions import db
from app.models import (Usuario, Paciente, Cita, HistoriaClinica, FichaAdmision, Odontograma,
                        Evolucion, Tratamiento, Actividad)


def sembrar(forzar=False):
    if Usuario.query.first() and not forzar:
        return

    admin = Usuario(email="admin@clinica.com", rol="admin", nombre="Valeria Rocha", telefono="70000001")
    admin.set_password("admin123")
    doctor = Usuario(email="doctor@clinica.com", rol="doctor", nombre="Dr. Andrés Mamani",
                     telefono="70000002", especialidad="Odontología general")
    doctor.set_password("doctor123")
    db.session.add_all([admin, doctor])

    base = [
        ("Ana", "Flores", "4567214", date(1992, 3, 14), "F", "Soltera", "Universitario", "Contadora", "71234210"),
        ("Carlos", "Rojas", "5521582", date(1985, 7, 2), "M", "Casado", "Técnico", "Electricista", "71891183"),
        ("Elena", "Quispe", "6012039", date(1978, 11, 20), "F", "Casada", "Secundaria", "Comerciante", "62453021"),
        ("Mateo", "Vargas", "7311761", date(2001, 5, 9), "M", "Soltero", "Universitario", "Estudiante", "77219904"),
        ("Lucía", "Soto", "8122443", date(1996, 1, 30), "F", "Soltera", "Universitario", "Diseñadora", "63355821"),
        ("Pablo", "Lima", "3920887", date(1969, 9, 12), "M", "Casado", "Primaria", "Sastre", "71122652"),
    ]
    pacientes = []
    for n, a, ci, fn, sx, ec, gi, oc, tel in base:
        p = Paciente(nombres=n, apellidos=a, ci=ci, fecha_nacimiento=fn, sexo=sx, estado_civil=ec,
                     grado_instruccion=gi, ocupacion=oc, telefono=tel, direccion="El Alto, zona Villa Esperanza",
                     emergencia_contacto="Familiar directo", emergencia_telefono="70011223")
        pacientes.append(p)
        db.session.add(p)

    # La primera paciente tiene cuenta de acceso
    u = Usuario(email="paciente@clinica.com", rol="paciente", nombre="Ana Flores", telefono="71234210")
    u.set_password("paciente123")
    db.session.add(u)
    pacientes[0].usuario = u
    db.session.flush()

    hoy = date.today()
    lunes = hoy - timedelta(days=hoy.weekday())
    agenda = [
        (0, 0, "09:00", "Limpieza", "Periodoncia", "confirmada"),
        (1, 1, "10:30", "Control", "Operatoria", "espera"),
        (2, 2, "11:30", "Periodoncia", "Periodoncia", "confirmada"),
        (3, 3, "14:00", "Evaluación", "Historia Clínica", "pendiente"),
        (4, 4, "15:30", "Control", "Endodoncia", "confirmada"),
        (5, 1, "16:00", "Revisión", "Operatoria", "pendiente"),
    ]
    for i, dia, hora, motivo, area, estado in agenda:
        db.session.add(Cita(paciente=pacientes[i], fecha=lunes + timedelta(days=dia), hora=hora,
                            motivo=motivo, area=area, estado=estado))
    # Citas de hoy y pasadas
    db.session.add(Cita(paciente=pacientes[2], fecha=hoy, hora="09:30", motivo="Control de encías",
                        area="Periodoncia", estado="confirmada"))
    db.session.add(Cita(paciente=pacientes[5], fecha=hoy, hora="11:00", motivo="Evaluación inicial",
                        area="Historia Clínica", estado="pendiente", solicitada_por_paciente=True))
    for k, p in enumerate(pacientes):
        db.session.add(Cita(paciente=p, fecha=hoy - timedelta(days=5 + k * 4), hora="10:00",
                            motivo="Consulta", area="Historia Clínica", estado="atendida"))
    db.session.add(Cita(paciente=pacientes[0], fecha=hoy + timedelta(days=9), hora="09:00",
                        motivo="Control y limpieza dental", area="Periodoncia", estado="confirmada"))

    ana = pacientes[0]
    odo = {
        "16": {"estado": "", "caras": {"O": "caries", "M": "caries"}, "obs": "Caries oclusal profunda"},
        "26": {"estado": "", "caras": {"O": "obturado"}, "obs": ""},
        "36": {"estado": "endodoncia", "caras": {"O": "obturado", "D": "obturado"}, "obs": "Tratamiento de conducto 2024"},
        "46": {"estado": "corona", "caras": {}, "obs": ""},
        "18": {"estado": "ausente", "caras": {}, "obs": ""},
        "38": {"estado": "extraccion", "caras": {}, "obs": "Tercer molar semi-incluido"},
        "14": {"estado": "", "caras": {"V": "sellante"}, "obs": ""},
    }
    db.session.add(Odontograma(paciente=ana, datos=odo, observaciones="Higiene regular. Control en 6 meses."))
    db.session.add(HistoriaClinica(
        paciente=ana, numero="3139", fecha=hoy - timedelta(days=5), operador="Univ. J. Condori",
        docente=doctor.nombre, odontograma=odo,
        datos={
            "motivo": "Control y limpieza dental",
            "enfermedad_actual": "Paciente refiere sensibilidad al frío en pieza 16 desde hace dos semanas. Cepillado 2 veces al día.",
            "ap": {"0": {"sn": "NO", "obs": "", "fam": ""}, "2": {"sn": "NO", "obs": "", "fam": "Madre hipertensa"}},
            "preguntas": {"1": {"sn": "NO", "obs": ""}},
            "estado_salud": "Bueno", "estado_nutricional": "Normal", "hidratacion": "Normohidratación",
            "peso": "58", "talla": "1.60", "temperatura": "36.5", "pulso": "72", "presion": "120/80", "fr": "18",
            "perfil": "Recto", "higiene": "Regular", "alergia_anestesia": "NO",
            "dieta": ["Balanceada"], "gl_0": "Permeable", "gl_1": "Permeable", "gl_2": "Permeable", "gl_3": "Permeable",
            "diagnostico": "Caries dental en pieza 16 (oclusal y mesial). Gingivitis leve asociada a placa.",
            "plan": "Profilaxis y destartraje. Restauración con resina en pieza 16. Control en 6 meses.",
            "derivacion": ["Periodoncia", "Operatoria"],
        }))
    db.session.add(FichaAdmision(
        paciente=pacientes[5], numero="6323", fecha=hoy - timedelta(days=25), docente=doctor.nombre,
        datos={"motivo": "Quiero que me limpien los dientes",
               "enfermedad_actual": "Paciente refiere no presentar odontalgia. Frecuencia de cepillado 1 vez al día.",
               "estado_fisico": "Bueno", "peso": "78", "temperatura": "36.5", "pulso": "74", "presion": "97/55", "fr": "18",
               "asimetria": "NO", "cambio_color": "NO", "abultamiento": "NO", "ganglios": "No palpables",
               "atm_ruidos": "SI", "atm_tipo": "Unilaterales", "atm_obs": "Chasquidos",
               "mucosa_bucal": "Sin alteraciones aparentes", "mucosa_gingival": "Con alteraciones", "calculos": "NO",
               "diagnostico": "Patología periodontal", "area_derivada": ["Periodoncia"]}))
    db.session.add_all([
        Evolucion(paciente=ana, fecha=hoy - timedelta(days=5), pieza="—", procedimiento="Evaluación inicial",
                  descripcion="Se completa historia clínica y odontograma.", indicaciones="Uso de hilo dental diario."),
        Evolucion(paciente=ana, fecha=hoy - timedelta(days=60), pieza="36", procedimiento="Control endodoncia",
                  descripcion="Pieza asintomática, sin signos de reinfección."),
    ])
    db.session.add_all([
        Tratamiento(paciente=ana, area="Periodoncia", pieza="—", descripcion="Profilaxis y destartraje", estado="en_curso", sesiones=2, costo=150),
        Tratamiento(paciente=ana, area="Operatoria", pieza="16", descripcion="Restauración con resina (O-M)", estado="planificado", sesiones=1, costo=200),
        Tratamiento(paciente=ana, area="Endodoncia", pieza="36", descripcion="Tratamiento de conducto", estado="completado", sesiones=3, costo=600),
        Tratamiento(paciente=pacientes[5], area="Periodoncia", pieza="—", descripcion="Raspado y alisado radicular", estado="planificado", sesiones=2, costo=250),
    ])
    db.session.add_all([
        Actividad(usuario=doctor, mensaje="Registró una historia clínica para Ana Flores", modulo="historias",
                  fecha=datetime.now() - timedelta(minutes=12)),
        Actividad(usuario=admin, mensaje="Nueva cita agendada para Pablo Lima", modulo="agenda",
                  fecha=datetime.now() - timedelta(minutes=35)),
        Actividad(usuario=u, mensaje="Ana Flores inició sesión", modulo="acceso",
                  fecha=datetime.now() - timedelta(hours=3)),
    ])
    db.session.commit()


@click.command("seed")
@with_appcontext
def seed_command():
  
    db.drop_all()
    db.create_all()
    sembrar(forzar=True)
    completar_pacientes()
    click.echo("Base de datos reiniciada con datos de demostración.")



# Pacientes adicionales (ficticios). Se agregan solo si aún no existen (por CI),


PACIENTES_EXTRA = [
    ("María José", "Mamani Choque", "6834512", date(1990, 4, 18), "F", "Casada", "Universitario", "Profesora", "71548823", "El Alto, zona 16 de Julio"),
    ("Jorge Luis", "Condori Apaza", "5938471", date(1983, 8, 25), "M", "Casado", "Técnico", "Mecánico", "72019934", "El Alto, Ciudad Satélite"),
    ("Rosa", "Huanca Laura", "4721093", date(1975, 2, 3), "F", "Casada", "Secundaria", "Comerciante", "67012245", "El Alto, zona Ballivián"),
    ("Diego", "Ticona Patzi", "9012387", date(2003, 10, 11), "M", "Soltero", "Universitario", "Estudiante", "77654410", "El Alto, Villa Adela"),
    ("Gabriela", "Choque Ramos", "8456721", date(1998, 6, 22), "F", "Soltera", "Universitario", "Enfermera", "73390018", "La Paz, Miraflores"),
    ("Fernando", "Aruquipa Limachi", "4398210", date(1972, 12, 9), "M", "Casado", "Secundaria", "Chofer", "71876601", "El Alto, Río Seco"),
    ("Valentina", "Quispe Mamani", "13254876", date(2016, 3, 15), "F", "Soltera", "Primaria", "Estudiante", "70122334", "El Alto, Villa Esperanza"),
    ("Sebastián", "Callisaya Ticona", "13987102", date(2014, 9, 1), "M", "Soltero", "Primaria", "Estudiante", "70122335", "El Alto, Senkata"),
    ("Patricia", "Gutiérrez Flores", "5123987", date(1987, 1, 27), "F", "Divorciada", "Universitario", "Abogada", "72589014", "La Paz, Sopocachi"),
    ("Juan Carlos", "Alanoca Mendoza", "3876520", date(1966, 5, 30), "M", "Casado", "Primaria", "Albañil", "67345589", "El Alto, zona Rosas Pampa"),
    ("Carmen", "Nina Calle", "4987123", date(1980, 7, 14), "F", "Casada", "Secundaria", "Ama de casa", "71203367", "El Alto, Villa Dolores"),
    ("Luis Fernando", "Poma Quisbert", "7654398", date(1995, 11, 5), "M", "Soltero", "Universitario", "Ingeniero", "76091123", "El Alto, Ciudad Satélite"),
    ("Daniela", "Vargas Copa", "8890231", date(2000, 2, 19), "F", "Soltera", "Universitario", "Estudiante", "77812290", "El Alto, Villa Esperanza"),
    ("Ricardo", "Mendoza Cruz", "4210987", date(1970, 4, 8), "M", "Casado", "Técnico", "Carpintero", "71456678", "El Alto, zona Los Andes"),
    ("Silvia", "Torrez Huanca", "6098345", date(1988, 9, 29), "F", "Casada", "Universitario", "Secretaria", "72234451", "La Paz, Villa Fátima"),
    ("Mateo Andrés", "Limachi Yujra", "14321098", date(2018, 6, 12), "M", "Soltero", "Inicial", "—", "70988112", "El Alto, Villa Adela"),
    ("Isabel", "Apaza Chura", "3567219", date(1962, 1, 21), "F", "Viuda", "Primaria", "Comerciante", "67890012", "El Alto, zona 12 de Octubre"),
    ("Óscar", "Quisbert Mamani", "5789034", date(1984, 3, 3), "M", "Casado", "Secundaria", "Policía", "73345567", "El Alto, Río Seco"),
    ("Camila", "Rojas Chambi", "9345761", date(2005, 8, 17), "F", "Soltera", "Secundaria", "Estudiante", "77001234", "El Alto, Senkata"),
    ("Hugo", "Chambi Tola", "3012874", date(1958, 10, 2), "M", "Casado", "Primaria", "Jubilado", "71190087", "El Alto, Villa Esperanza"),
    ("Paola", "Yujra Callisaya", "7120938", date(1993, 12, 24), "F", "Casada", "Universitario", "Contadora", "72678890", "El Alto, Ciudad Satélite"),
    ("Miguel Ángel", "Copa Nina", "6543217", date(1989, 5, 16), "M", "Soltero", "Técnico", "Electricista", "76543398", "La Paz, Villa San Antonio"),
    ("Lizeth", "Laura Poma", "8012376", date(1997, 7, 7), "F", "Soltera", "Universitario", "Psicóloga", "73987765", "El Alto, zona Ballivián"),
    ("Ramiro", "Tola Gutiérrez", "4456102", date(1976, 11, 13), "M", "Casado", "Secundaria", "Panadero", "71672239", "El Alto, Villa Dolores"),
    ("Sofía", "Cruz Alanoca", "13765409", date(2012, 4, 25), "F", "Soltera", "Primaria", "Estudiante", "70345598", "El Alto, Villa Esperanza"),
    ("Wilson", "Patzi Torrez", "5302198", date(1981, 2, 10), "M", "Casado", "Universitario", "Docente", "72456612", "El Alto, zona 16 de Julio"),
    ("Verónica", "Chura Aruquipa", "6678120", date(1991, 9, 8), "F", "Casada", "Técnico", "Cosmetóloga", "76219980", "El Alto, Villa Adela"),
    ("Alejandro", "Ramos Quispe", "8567342", date(1999, 1, 3), "M", "Soltero", "Universitario", "Estudiante", "77345521", "La Paz, Obrajes"),
    ("Norma", "Calle Condori", "3789012", date(1968, 6, 19), "F", "Casada", "Primaria", "Artesana", "67123390", "El Alto, Senkata"),
    ("Kevin", "Mamani Huanca", "9876123", date(2007, 12, 1), "M", "Soltero", "Secundaria", "Estudiante", "77890034", "El Alto, Río Seco"),
]

# (área, motivo, tratamiento, pieza, sesiones, costo)
_ATENCIONES = [
    ("Periodoncia", "Limpieza dental", "Profilaxis y destartraje", "—", 2, 150),
    ("Operatoria", "Dolor al comer dulce", "Restauración con resina", "26", 1, 180),
    ("Endodoncia", "Dolor espontáneo intenso", "Tratamiento de conducto", "46", 3, 600),
    ("Cirugía", "Molestia en muela del juicio", "Exodoncia de tercer molar", "38", 1, 350),
    ("Odontopediatría", "Control del niño", "Aplicación de flúor y sellantes", "—", 1, 120),
    ("Prótesis Fija", "Diente fracturado", "Corona metal-cerámica", "21", 3, 900),
    ("Prótesis Removible", "Faltan piezas", "Prótesis parcial removible", "—", 4, 1200),
    ("Ortodoncia", "Dientes apiñados", "Ortodoncia con brackets metálicos", "—", 24, 5500),
    ("Operatoria", "Mancha en diente", "Sellante de fosas y fisuras", "36", 1, 80),
    ("Periodoncia", "Sangrado de encías", "Raspado y alisado radicular", "—", 2, 250),
]
_HORAS = ["08:30", "09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "14:00", "14:30", "15:00", "15:30", "16:00", "16:30"]


def completar_pacientes():
    
    try:
        existentes = {ci for (ci,) in db.session.query(Paciente.ci).all()}
    except Exception:
        db.session.rollback()
        return
    faltan = [p for p in PACIENTES_EXTRA if p[2] not in existentes]
    if not faltan:
        return

    hoy = date.today()
    for idx, (n, a, ci, fn, sx, ec, gi, oc, tel, dir_) in enumerate(PACIENTES_EXTRA):
        if ci not in {f[2] for f in faltan}:
            continue
        edad = (hoy - fn).days // 365
        p = Paciente(nombres=n, apellidos=a, ci=ci, fecha_nacimiento=fn, sexo=sx, estado_civil=ec,
                     grado_instruccion=gi, ocupacion=oc, telefono=tel, direccion=dir_,
                     emergencia_contacto="Familiar directo", emergencia_telefono="7" + tel[1:][::-1][:7],
                     creado=datetime.combine(hoy - timedelta(days=200 - idx * 6), datetime.min.time()))
        db.session.add(p)

       
        if edad < 13:
            at = _ATENCIONES[4]
        else:
            at = _ATENCIONES[idx % len(_ATENCIONES)]
            if at[0] == "Odontopediatría":
                at = _ATENCIONES[0]
        area, motivo, trat, pieza, ses, costo = at

       
        f1 = hoy - timedelta(days=150 - idx * 4)
        db.session.add(Cita(paciente=p, fecha=f1, hora=_HORAS[idx % len(_HORAS)], motivo="Evaluación inicial",
                            area="Historia Clínica", estado="atendida"))
        
        f2 = f1 + timedelta(days=7 + idx % 5)
        if f2 < hoy:
            db.session.add(Cita(paciente=p, fecha=f2, hora=_HORAS[(idx + 3) % len(_HORAS)], motivo=motivo,
                                area=area, estado="atendida"))
       
        if idx % 3 != 2:
            f3 = hoy + timedelta(days=1 + (idx * 2) % 20)
            if f3.weekday() == 6:  # domingo
                f3 += timedelta(days=1)
            db.session.add(Cita(paciente=p, fecha=f3, hora=_HORAS[(idx + 5) % len(_HORAS)], motivo="Control",
                                area=area, estado="confirmada" if idx % 2 == 0 else "pendiente",
                                solicitada_por_paciente=(idx % 4 == 1)))

        estado = ["completado", "en_curso", "planificado"][idx % 3]
        db.session.add(Tratamiento(paciente=p, area=area, pieza=pieza, descripcion=trat,
                                   estado=estado, sesiones=ses, costo=costo))
        db.session.add(Evolucion(paciente=p, fecha=f1, pieza="—", procedimiento="Evaluación inicial",
                                 descripcion=f"Motivo de consulta: {motivo.lower()}. Se registra odontograma y plan de tratamiento.",
                                 indicaciones="Cepillado 3 veces al día y uso de hilo dental."))
    db.session.commit()
