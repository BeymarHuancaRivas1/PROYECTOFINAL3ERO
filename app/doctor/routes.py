import json
from datetime import date, timedelta, datetime

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import current_user
from sqlalchemy import or_, func

from app.extensions import db
from app.models import (Paciente, Cita, HistoriaClinica, FichaAdmision, Odontograma, Evolucion,
                        Tratamiento, Actividad, ESTADOS_CITA, ESTADOS_TRATAMIENTO)
from app.clinico.esquemas import HISTORIA, FICHA, leer_formulario, completitud
from app.utils import rol_requerido, registrar, parse_fecha, HORARIOS, DIAS_CORTO

bp = Blueprint("doctor", __name__, template_folder="templates")


@bp.before_request
@rol_requerido("doctor")
def proteger():
    pass


def _paciente(pid):
    return db.session.get(Paciente, pid) or abort(404)


def _odontograma(p):
    if not p.odontograma:
        p.odontograma = Odontograma(datos={})
        db.session.flush()
    return p.odontograma


def _leer_odo(texto):
    try:
        d = json.loads(texto or "{}")
        return d if isinstance(d, dict) else {}
    except ValueError:
        return {}


def _siguiente_numero(modelo, inicio):
    ultimo = db.session.query(func.max(modelo.id)).scalar() or 0
    return str(inicio + ultimo + 1)



@bp.route("/")
def inicio():
    hoy = date.today()
    citas_hoy = Cita.query.filter_by(fecha=hoy).filter(Cita.estado != "cancelada").order_by(Cita.hora).all()
    lunes = hoy - timedelta(days=hoy.weekday())
    semana = []
    for i in range(7):
        d = lunes + timedelta(days=i)
        semana.append(("LMXJVSD"[i], Cita.query.filter_by(fecha=d).filter(Cita.estado != "cancelada").count(), d == hoy))
    stats = {
        "hoy": len(citas_hoy),
        "pendientes": Cita.query.filter_by(estado="pendiente").count(),
        "pacientes": Paciente.query.filter_by(activo=True).count(),
        "tratamientos": Tratamiento.query.filter(Tratamiento.estado.in_(["planificado", "en_curso"])).count(),
    }
    ayer = Cita.query.filter_by(fecha=hoy - timedelta(days=1)).count()
    actividad = Actividad.query.order_by(Actividad.fecha.desc()).limit(6).all()
    proximas = (Cita.query.filter(Cita.fecha > hoy, Cita.estado.in_(["confirmada", "pendiente", "espera"]))
                .order_by(Cita.fecha, Cita.hora).limit(5).all())
    return render_template("doctor/inicio.html", citas_hoy=citas_hoy, semana=semana, stats=stats,
                           ayer=ayer, actividad=actividad, proximas=proximas, hoy=hoy)



@bp.route("/agenda")
def agenda():
    hoy = date.today()
    ref = parse_fecha(request.args.get("semana")) or hoy
    lunes = ref - timedelta(days=ref.weekday())
    dias = [lunes + timedelta(days=i) for i in range(6)]  # lunes a sábado
    citas = Cita.query.filter(Cita.fecha >= dias[0], Cita.fecha <= dias[-1]).order_by(Cita.hora).all()
    por_dia = {d: [c for c in citas if c.fecha == d] for d in dias}
    proximas = (Cita.query.filter(Cita.fecha >= hoy, Cita.estado.in_(["confirmada", "pendiente", "espera"]))
                .order_by(Cita.fecha, Cita.hora).limit(6).all())
    pacientes = Paciente.query.filter_by(activo=True).order_by(Paciente.nombres).all()
    return render_template("doctor/agenda.html", dias=dias, por_dia=por_dia, hoy=hoy, lunes=lunes,
                           proximas=proximas, pacientes=pacientes, horarios=HORARIOS,
                           dias_corto=DIAS_CORTO, timedelta=timedelta,
                           preseleccion=request.args.get("paciente", type=int))


def _conflicto(fecha, hora, excluir=None):
    q = Cita.query.filter_by(fecha=fecha, hora=hora).filter(Cita.estado != "cancelada")
    if excluir:
        q = q.filter(Cita.id != excluir)
    return q.first()


@bp.route("/citas/nueva", methods=["POST"])
def cita_nueva():
    f = request.form
    p = _paciente(f.get("paciente_id", type=int))
    fecha = parse_fecha(f.get("fecha"))
    if not fecha or not f.get("hora"):
        flash("Indica fecha y hora de la cita.", "error")
    elif _conflicto(fecha, f["hora"]):
        flash(f"Ya existe una cita el {fecha.strftime('%d/%m')} a las {f['hora']}.", "error")
    else:
        c = Cita(paciente=p, fecha=fecha, hora=f["hora"], motivo=f.get("motivo"), area=f.get("area"),
                 duracion=f.get("duracion", 30, type=int), estado=f.get("estado", "confirmada"), notas=f.get("notas"))
        db.session.add(c)
        registrar(f"Nueva cita para {p.nombre_completo} el {fecha.strftime('%d/%m')} {c.hora}", "agenda")
        db.session.commit()
        flash("Cita registrada.", "success")
        return redirect(url_for("doctor.agenda", semana=fecha.isoformat()))
    return redirect(request.referrer or url_for("doctor.agenda"))


@bp.route("/citas/<int:cid>", methods=["POST"])
def cita_actualizar(cid):
    c = db.session.get(Cita, cid) or abort(404)
    f = request.form
    if "solo_estado" in f:
        c.estado = f.get("estado", c.estado)
    else:
        fecha = parse_fecha(f.get("fecha")) or c.fecha
        hora = f.get("hora") or c.hora
        if (fecha, hora) != (c.fecha, c.hora) and _conflicto(fecha, hora, excluir=c.id):
            flash("Ese horario ya está ocupado.", "error")
            return redirect(request.referrer or url_for("doctor.agenda"))
        c.fecha, c.hora = fecha, hora
        c.estado = f.get("estado", c.estado)
        c.motivo = f.get("motivo", c.motivo)
        c.area = f.get("area", c.area)
        c.notas = f.get("notas", c.notas)
        c.duracion = f.get("duracion", c.duracion, type=int)
    registrar(f"Cita de {c.paciente.nombre_completo} → {ESTADOS_CITA[c.estado][0]}", "agenda")
    db.session.commit()
    flash("Cita actualizada.", "success")
    return redirect(request.referrer or url_for("doctor.agenda"))


@bp.route("/solicitudes")
def solicitudes():
    pendientes = Cita.query.filter_by(estado="pendiente").order_by(Cita.fecha, Cita.hora).all()
    return render_template("doctor/solicitudes.html", citas=pendientes)


@bp.route("/pacientes")
def pacientes():
    q = request.args.get("q", "").strip()
    estado = request.args.get("estado", "activos")
    orden = request.args.get("orden", "recientes")
    query = Paciente.query
    if q:
        like = f"%{q}%"
        query = query.filter(or_(Paciente.nombres.ilike(like), Paciente.apellidos.ilike(like),
                                 Paciente.ci.ilike(like), (Paciente.nombres + " " + Paciente.apellidos).ilike(like)))
    if estado == "activos":
        query = query.filter_by(activo=True)
    elif estado == "inactivos":
        query = query.filter_by(activo=False)
    query = query.order_by(Paciente.apellidos, Paciente.nombres) if orden == "nombre" else query.order_by(Paciente.creado.desc())
    page = query.paginate(page=request.args.get("page", 1, type=int), per_page=10, error_out=False)
    return render_template("doctor/pacientes.html", page=page, q=q, estado=estado, orden=orden)


CAMPOS_PACIENTE = ["nombres", "apellidos", "ci", "sexo", "estado_civil", "grado_instruccion", "ocupacion",
                   "direccion", "telefono", "emergencia_contacto", "emergencia_telefono"]


def _guardar_paciente(p, f):
    for k in CAMPOS_PACIENTE:
        setattr(p, k, (f.get(k) or "").strip() or None)
    p.fecha_nacimiento = parse_fecha(f.get("fecha_nacimiento"))


@bp.route("/pacientes/nuevo", methods=["GET", "POST"])
def paciente_nuevo():
    if request.method == "POST":
        f = request.form
        if not f.get("nombres") or not f.get("apellidos"):
            flash("Nombres y apellidos son obligatorios.", "error")
        elif f.get("ci") and Paciente.query.filter_by(ci=f["ci"].strip()).first():
            flash("Ya existe un paciente con ese CI.", "error")
        else:
            p = Paciente()
            _guardar_paciente(p, f)
            db.session.add(p)
            registrar(f"Registró al paciente {p.nombre_completo}", "pacientes")
            db.session.commit()
            flash("Paciente registrado. Ahora puedes abrir su historia clínica.", "success")
            return redirect(url_for("doctor.expediente", pid=p.id))
        return render_template("doctor/paciente_form.html", p=None, f=f)
    return render_template("doctor/paciente_form.html", p=None, f={})


@bp.route("/pacientes/<int:pid>/editar", methods=["GET", "POST"])
def paciente_editar(pid):
    p = _paciente(pid)
    if request.method == "POST":
        f = request.form
        otro = Paciente.query.filter(Paciente.ci == f.get("ci", "").strip(), Paciente.id != p.id).first() if f.get("ci") else None
        if otro:
            flash("Ese CI pertenece a otro paciente.", "error")
        else:
            _guardar_paciente(p, f)
            p.activo = bool(f.get("activo"))
            registrar(f"Actualizó los datos de {p.nombre_completo}", "pacientes")
            db.session.commit()
            flash("Datos actualizados.", "success")
            return redirect(url_for("doctor.expediente", pid=p.id))
    return render_template("doctor/paciente_form.html", p=p, f={})


@bp.route("/pacientes/<int:pid>")
def expediente(pid):
    p = _paciente(pid)
    tab = request.args.get("tab", "resumen")
    odo = p.odontograma
    ultima = p.historias[0] if p.historias else None
    ultima_ficha = p.fichas[0] if p.fichas else None
    return render_template("doctor/expediente.html", p=p, tab=tab, odo=odo, ultima=ultima,
                           ultima_ficha=ultima_ficha, HISTORIA=HISTORIA, completitud=completitud, hoy=date.today())



@bp.route("/historias")
def historias():
    q = request.args.get("q", "").strip()
    hq = HistoriaClinica.query.join(Paciente)
    fq = FichaAdmision.query.join(Paciente)
    if q:
        like = f"%{q}%"
        cond = or_(Paciente.nombres.ilike(like), Paciente.apellidos.ilike(like), Paciente.ci.ilike(like))
        hq, fq = hq.filter(or_(cond, HistoriaClinica.numero.ilike(like))), fq.filter(or_(cond, FichaAdmision.numero.ilike(like)))
    registros = ([("historia", h) for h in hq.all()] + [("ficha", f) for f in fq.all()])
    registros.sort(key=lambda r: (r[1].fecha, r[1].creado), reverse=True)
    return render_template("doctor/historias.html", registros=registros, q=q, completitud=completitud, HISTORIA=HISTORIA)


@bp.route("/pacientes/<int:pid>/historia/nueva", methods=["GET", "POST"])
def historia_nueva(pid):
    p = _paciente(pid)
    return _historia_form(p, None)


@bp.route("/historias/<int:hid>/editar", methods=["GET", "POST"])
def historia_editar(hid):
    h = db.session.get(HistoriaClinica, hid) or abort(404)
    return _historia_form(h.paciente, h)


def _historia_form(p, h):
    odo = _odontograma(p)
    if request.method == "POST":
        f = request.form
        nueva = h is None
        if nueva:
            h = HistoriaClinica(paciente=p, numero=f.get("numero") or _siguiente_numero(HistoriaClinica, 3100))
            db.session.add(h)
        h.numero = f.get("numero") or h.numero
        h.fecha = parse_fecha(f.get("fecha")) or date.today()
        h.area = f.get("area") or "Historia Clínica"
        h.operador = f.get("operador")
        h.docente = f.get("docente")
        h.datos = leer_formulario(HISTORIA, f)
        datos_odo = _leer_odo(f.get("odontograma_json"))
        h.odontograma = datos_odo
        odo.datos = datos_odo  # el odontograma del paciente se actualiza con el de la historia
        odo.desdentado_total = bool(f.get("desdentado_total"))
        odo.observaciones = f.get("odo_observaciones")
        # Filiación: se actualiza en el registro del paciente
        if f.get("nombres") and f.get("apellidos"):
            _guardar_paciente(p, f)
        registrar(f"{'Registró' if nueva else 'Actualizó'} la historia clínica N° {h.numero} de {p.nombre_completo}", "historias")
        db.session.commit()
        flash("Historia clínica guardada.", "success")
        return redirect(url_for("doctor.historia_ver", hid=h.id))
    numero = h.numero if h else _siguiente_numero(HistoriaClinica, 3100)
    return render_template("doctor/historia_form.html", p=p, h=h, odo=odo, HISTORIA=HISTORIA,
                           datos=(h.datos if h else {}) or {}, numero=numero,
                           odo_datos=(h.odontograma if h and h.odontograma else odo.datos) or {}, hoy=date.today())


@bp.route("/historias/<int:hid>")
def historia_ver(hid):
    h = db.session.get(HistoriaClinica, hid) or abort(404)
    return render_template("clinico/historia_ver.html", h=h, p=h.paciente, HISTORIA=HISTORIA,
                           pct=completitud(HISTORIA, h.datos), editable=True)



@bp.route("/pacientes/<int:pid>/ficha/nueva", methods=["GET", "POST"])
def ficha_nueva(pid):
    return _ficha_form(_paciente(pid), None)


@bp.route("/fichas/<int:fid>/editar", methods=["GET", "POST"])
def ficha_editar(fid):
    fi = db.session.get(FichaAdmision, fid) or abort(404)
    return _ficha_form(fi.paciente, fi)


def _ficha_form(p, fi):
    odo = _odontograma(p)
    if request.method == "POST":
        f = request.form
        nueva = fi is None
        if nueva:
            fi = FichaAdmision(paciente=p)
            db.session.add(fi)
        fi.numero = f.get("numero") or _siguiente_numero(FichaAdmision, 6300)
        fi.fecha = parse_fecha(f.get("fecha")) or date.today()
        fi.operador, fi.docente = f.get("operador"), f.get("docente")
        fi.datos = leer_formulario(FICHA, f)
        fi.odontograma = _leer_odo(f.get("odontograma_json"))
        odo.datos = fi.odontograma
        registrar(f"{'Registró' if nueva else 'Actualizó'} ficha de admisión N° {fi.numero} de {p.nombre_completo}", "historias")
        db.session.commit()
        flash("Ficha de admisión guardada.", "success")
        return redirect(url_for("doctor.ficha_ver", fid=fi.id))
    return render_template("doctor/ficha_form.html", p=p, fi=fi, FICHA=FICHA, datos=(fi.datos if fi else {}) or {},
                           numero=fi.numero if fi else _siguiente_numero(FichaAdmision, 6300),
                           odo_datos=(fi.odontograma if fi and fi.odontograma else odo.datos) or {}, hoy=date.today())


@bp.route("/fichas/<int:fid>")
def ficha_ver(fid):
    fi = db.session.get(FichaAdmision, fid) or abort(404)
    return render_template("clinico/ficha_ver.html", fi=fi, p=fi.paciente, FICHA=FICHA, editable=True)



@bp.route("/odontograma")
def odontogramas():
    q = request.args.get("q", "").strip()
    query = Paciente.query.filter_by(activo=True)
    if q:
        like = f"%{q}%"
        query = query.filter(or_(Paciente.nombres.ilike(like), Paciente.apellidos.ilike(like), Paciente.ci.ilike(like)))
    return render_template("doctor/odontogramas.html", pacientes=query.order_by(Paciente.apellidos).all(), q=q)


@bp.route("/pacientes/<int:pid>/odontograma", methods=["GET", "POST"])
def odontograma(pid):
    p = _paciente(pid)
    odo = _odontograma(p)
    if request.method == "POST":
        odo.datos = _leer_odo(request.form.get("odontograma_json"))
        odo.desdentado_total = bool(request.form.get("desdentado_total"))
        odo.observaciones = request.form.get("odo_observaciones")
        registrar(f"Actualizó el odontograma de {p.nombre_completo}", "odontograma")
        db.session.commit()
        flash("Odontograma guardado.", "success")
        return redirect(url_for("doctor.odontograma", pid=p.id))
    db.session.commit()
    return render_template("doctor/odontograma.html", p=p, odo=odo)


@bp.route("/pacientes/<int:pid>/evoluciones", methods=["POST"])
def evolucion_nueva(pid):
    p = _paciente(pid)
    f = request.form
    if not f.get("procedimiento"):
        flash("Indica el procedimiento realizado.", "error")
    else:
        db.session.add(Evolucion(paciente=p, fecha=parse_fecha(f.get("fecha")) or date.today(), pieza=f.get("pieza"),
                                 procedimiento=f["procedimiento"], descripcion=f.get("descripcion"),
                                 indicaciones=f.get("indicaciones")))
        if f.get("cita_id"):
            c = db.session.get(Cita, int(f["cita_id"]))
            if c:
                c.estado = "atendida"
        registrar(f"Registró evolución '{f['procedimiento']}' de {p.nombre_completo}", "historias")
        db.session.commit()
        flash("Evolución registrada.", "success")
    return redirect(url_for("doctor.expediente", pid=p.id, tab="evoluciones"))


@bp.route("/tratamientos")
def tratamientos():
    estado = request.args.get("estado", "")
    q = Tratamiento.query.join(Paciente)
    if estado:
        q = q.filter(Tratamiento.estado == estado)
    items = q.order_by(Tratamiento.creado.desc()).all()
    resumen = {k: Tratamiento.query.filter_by(estado=k).count() for k in ESTADOS_TRATAMIENTO}
    return render_template("doctor/tratamientos.html", items=items, estado=estado, resumen=resumen)


@bp.route("/pacientes/<int:pid>/tratamientos", methods=["POST"])
def tratamiento_nuevo(pid):
    p = _paciente(pid)
    f = request.form
    if not f.get("descripcion"):
        flash("Describe el tratamiento.", "error")
    else:
        db.session.add(Tratamiento(paciente=p, area=f.get("area"), pieza=f.get("pieza"), descripcion=f["descripcion"],
                                   estado=f.get("estado", "planificado"), sesiones=f.get("sesiones", 1, type=int),
                                   costo=f.get("costo", 0, type=float)))
        registrar(f"Añadió tratamiento '{f['descripcion']}' a {p.nombre_completo}", "tratamientos")
        db.session.commit()
        flash("Tratamiento añadido al plan.", "success")
    return redirect(url_for("doctor.expediente", pid=p.id, tab="tratamientos"))


@bp.route("/tratamientos/<int:tid>", methods=["POST"])
def tratamiento_estado(tid):
    t = db.session.get(Tratamiento, tid) or abort(404)
    t.estado = request.form.get("estado", t.estado)
    registrar(f"Tratamiento '{t.descripcion}' de {t.paciente.nombre_completo} → {ESTADOS_TRATAMIENTO[t.estado][0]}", "tratamientos")
    db.session.commit()
    flash("Estado del tratamiento actualizado.", "success")
    return redirect(request.referrer or url_for("doctor.tratamientos"))



@bp.route("/reportes")
def reportes():
    from app.clinico.reportes import resumen
    q = request.args.get("q", "").strip()
    query = Paciente.query
    if q:
        like = f"%{q}%"
        query = query.filter(or_(Paciente.nombres.ilike(like), Paciente.apellidos.ilike(like), Paciente.ci.ilike(like)))
    filas = [(p, resumen(p)) for p in query.order_by(Paciente.apellidos).all()]
    return render_template("doctor/reportes.html", filas=filas, q=q)


@bp.route("/pacientes/<int:pid>/reporte")
def reporte_paciente(pid):
    from app.clinico.reportes import resumen
    p = _paciente(pid)
    registrar(f"Generó el reporte de {p.nombre_completo}", "reportes", commit=True)
    return render_template("clinico/reporte_paciente.html", p=p, r=resumen(p), modo="doctor",
                           completo=bool(request.args.get("completo")), HISTORIA=HISTORIA, FICHA=FICHA,
                           volver=url_for("doctor.expediente", pid=p.id),
                           csv_url=url_for("doctor.reporte_csv", pid=p.id))


@bp.route("/pacientes/<int:pid>/reporte.csv")
def reporte_csv(pid):
    from app.clinico.reportes import csv_paciente
    return csv_paciente(_paciente(pid), clinico=True)
