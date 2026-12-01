from datetime import date, datetime

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort, jsonify
from flask_login import current_user

from app.extensions import db
from app.models import Cita, HistoriaClinica, FichaAdmision, Usuario, Paciente
from app.clinico.esquemas import HISTORIA, FICHA
from app.utils import rol_requerido, registrar, parse_fecha, HORARIOS

bp = Blueprint("paciente", __name__, template_folder="templates")


@bp.before_request
@rol_requerido("paciente")
def proteger():
    pass


def yo():
    p = current_user.paciente
    if not p:  
        partes = current_user.nombre.split(" ", 1)
        p = Paciente(usuario=current_user, nombres=partes[0], apellidos=partes[1] if len(partes) > 1 else "")
        db.session.add(p)
        db.session.commit()
    return p


def _libres(fecha):
    ocupadas = {c.hora for c in Cita.query.filter_by(fecha=fecha).filter(Cita.estado != "cancelada")}
    ahora = datetime.now()
    return [h for h in HORARIOS if h not in ocupadas and
            (fecha > ahora.date() or (fecha == ahora.date() and h > ahora.strftime("%H:%M")))]


@bp.route("/")
def inicio():
    p = yo()
    hoy = date.today()
    proxima = next((c for c in sorted(p.citas, key=lambda c: (c.fecha, c.hora))
                    if c.fecha >= hoy and c.estado in ("confirmada", "pendiente", "espera")), None)
    activos = [t for t in p.tratamientos if t.estado in ("planificado", "en_curso")]
    indicacion = next((e for e in p.evoluciones if e.indicaciones), None)
    return render_template("paciente/inicio.html", p=p, proxima=proxima, activos=activos,
                           indicacion=indicacion, hoy=hoy)


@bp.route("/citas")
def citas():
    p = yo()
    hoy = date.today()
    futuras = sorted([c for c in p.citas if c.fecha >= hoy and c.estado != "atendida"], key=lambda c: (c.fecha, c.hora))
    pasadas = [c for c in p.citas if c not in futuras]
    return render_template("paciente/citas.html", p=p, futuras=futuras, pasadas=pasadas, hoy=hoy)


@bp.route("/citas/horarios")
def horarios():
    fecha = parse_fecha(request.args.get("fecha"))
    if not fecha or fecha < date.today() or fecha.weekday() == 6:
        return jsonify([])
    return jsonify(_libres(fecha))


@bp.route("/citas/solicitar", methods=["POST"])
def solicitar():
    p = yo()
    f = request.form
    fecha = parse_fecha(f.get("fecha"))
    hora = f.get("hora")
    if not fecha or not hora:
        flash("Selecciona una fecha y un horario disponible.", "error")
    elif fecha.weekday() == 6:
        flash("La clínica no atiende los domingos.", "error")
    elif hora not in _libres(fecha):
        flash("Ese horario ya no está disponible. Elige otro.", "error")
    elif sum(1 for c in p.citas if c.estado == "pendiente") >= 3:
        flash("Ya tienes 3 solicitudes pendientes. Espera la confirmación antes de pedir otra.", "error")
    else:
        db.session.add(Cita(paciente=p, fecha=fecha, hora=hora, area=f.get("area") or "Historia Clínica",
                            motivo=f.get("motivo"), notas=f.get("notas"), estado="pendiente",
                            solicitada_por_paciente=True))
        registrar(f"{p.nombre_completo} solicitó una cita para el {fecha.strftime('%d/%m')} {hora}", "agenda")
        db.session.commit()
        flash("Solicitud enviada. Recibirás la confirmación de la clínica.", "success")
    return redirect(url_for("paciente.citas"))


@bp.route("/citas/<int:cid>/cancelar", methods=["POST"])
def cancelar(cid):
    c = db.session.get(Cita, cid) or abort(404)
    if c.paciente_id != yo().id:
        abort(403)
    if c.fecha < date.today() or c.estado in ("atendida", "cancelada"):
        flash("Esta cita ya no se puede cancelar.", "error")
    else:
        c.estado = "cancelada"
        registrar(f"{c.paciente.nombre_completo} canceló su cita del {c.fecha.strftime('%d/%m')} {c.hora}", "agenda")
        db.session.commit()
        flash("Cita cancelada.", "info")
    return redirect(url_for("paciente.citas"))


@bp.route("/historial")
def historial():
    p = yo()
    return render_template("paciente/historial.html", p=p)


@bp.route("/historial/historia/<int:hid>")
def ver_historia(hid):
    h = db.session.get(HistoriaClinica, hid) or abort(404)
    if h.paciente_id != yo().id:
        abort(403)
    return render_template("clinico/historia_ver.html", h=h, p=h.paciente, HISTORIA=HISTORIA, editable=False)


@bp.route("/historial/ficha/<int:fid>")
def ver_ficha(fid):
    fi = db.session.get(FichaAdmision, fid) or abort(404)
    if fi.paciente_id != yo().id:
        abort(403)
    return render_template("clinico/ficha_ver.html", fi=fi, p=fi.paciente, FICHA=FICHA, editable=False)


@bp.route("/odontograma")
def odontograma():
    return render_template("paciente/odontograma.html", p=yo())


@bp.route("/tratamientos")
def tratamientos():
    return render_template("paciente/tratamientos.html", p=yo())


@bp.route("/perfil", methods=["GET", "POST"])
def perfil():
    p = yo()
    if request.method == "POST":
        f = request.form
        email = f.get("email", "").strip().lower()
        if email and email != current_user.email and Usuario.query.filter_by(email=email).first():
            flash("Ese correo ya está en uso.", "error")
        else:
            for k in ("telefono", "direccion", "ocupacion", "estado_civil", "grado_instruccion",
                      "emergencia_contacto", "emergencia_telefono"):
                setattr(p, k, f.get(k, "").strip() or None)
            if email:
                current_user.email = email
            current_user.telefono = p.telefono
            registrar(f"{p.nombre_completo} actualizó sus datos de contacto", "pacientes")
            db.session.commit()
            flash("Tus datos fueron actualizados.", "success")
            return redirect(url_for("paciente.perfil"))
    return render_template("paciente/perfil.html", p=p)


@bp.route("/reporte")
def reporte():
    from app.clinico.reportes import resumen
    p = yo()
    return render_template("clinico/reporte_paciente.html", p=p, r=resumen(p), modo="paciente",
                           completo=bool(request.args.get("completo")), HISTORIA=HISTORIA, FICHA=FICHA,
                           volver=url_for("paciente.inicio"), csv_url=url_for("paciente.reporte_csv"))


@bp.route("/reporte.csv")
def reporte_csv():
    from app.clinico.reportes import csv_paciente
    return csv_paciente(yo(), clinico=True)
