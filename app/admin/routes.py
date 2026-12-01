import csv
import io
import secrets
from collections import Counter
from datetime import date, timedelta

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort, Response
from flask_login import current_user
from sqlalchemy import or_

from app.extensions import db
from app.models import (Usuario, Paciente, Cita, Tratamiento, Actividad, Configuracion, HistoriaClinica,
                        FichaAdmision, ROLES, ESTADOS_CITA, ESTADOS_TRATAMIENTO, AREAS)
from app.utils import rol_requerido, registrar, parse_fecha, MESES

bp = Blueprint("admin", __name__, template_folder="templates")


@bp.before_request
@rol_requerido("admin")
def proteger():
    pass


def _meses_atras(n):
    hoy = date.today().replace(day=1)
    out = []
    y, m = hoy.year, hoy.month
    for _ in range(n):
        out.append((y, m))
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return list(reversed(out))


def _citas_por_mes(n=6):
    citas = Cita.query.filter(Cita.estado != "cancelada").all()
    c = Counter((x.fecha.year, x.fecha.month) for x in citas)
    return [(MESES[m - 1].capitalize(), c.get((y, m), 0)) for y, m in _meses_atras(n)]



@bp.route("/")
def inicio():
    hoy = date.today()
    stats = {
        "usuarios": Usuario.query.count(),
        "pacientes": Paciente.query.count(),
        "cuentas_pac": Usuario.query.filter_by(rol="paciente").count(),
        "citas_hoy": Cita.query.filter_by(fecha=hoy).filter(Cita.estado != "cancelada").count(),
        "pendientes": Cita.query.filter_by(estado="pendiente").count(),
        "historias": HistoriaClinica.query.count() + FichaAdmision.query.count(),
        "nuevos_mes": Paciente.query.filter(Paciente.creado >= hoy.replace(day=1)).count(),
    }
    doctor = Usuario.query.filter_by(rol="doctor").first()
    actividad = Actividad.query.order_by(Actividad.fecha.desc()).limit(8).all()
    por_estado = Counter(c.estado for c in Cita.query.all())
    return render_template("admin/inicio.html", stats=stats, doctor=doctor, actividad=actividad,
                           meses=_citas_por_mes(), por_estado=por_estado, hoy=hoy)



@bp.route("/usuarios")
def usuarios():
    rol = request.args.get("rol", "")
    q = request.args.get("q", "").strip()
    query = Usuario.query
    if rol:
        query = query.filter_by(rol=rol)
    if q:
        query = query.filter(or_(Usuario.nombre.ilike(f"%{q}%"), Usuario.email.ilike(f"%{q}%")))
    conteo = {r: Usuario.query.filter_by(rol=r).count() for r in ROLES}
    return render_template("admin/usuarios.html", usuarios=query.order_by(Usuario.rol, Usuario.nombre).all(),
                           rol=rol, q=q, conteo=conteo, hay_doctor=conteo["doctor"] > 0)


@bp.route("/usuarios/nuevo", methods=["GET", "POST"])
def usuario_nuevo():
    hay_doctor = Usuario.query.filter_by(rol="doctor").first() is not None
    f = request.form
    if request.method == "POST":
        rol = f.get("rol")
        email = f.get("email", "").strip().lower()
        errores = []
        if rol not in ROLES:
            errores.append("Rol no válido.")
        if rol == "doctor" and hay_doctor:
            errores.append("El sistema trabaja con un único odontólogo(a). Edita la cuenta existente.")
        if not email or not f.get("nombre") or len(f.get("password", "")) < 6:
            errores.append("Nombre, correo y una contraseña de al menos 6 caracteres son obligatorios.")
        if Usuario.query.filter_by(email=email).first():
            errores.append("Ese correo ya está registrado.")
        existente = None
        if rol == "paciente":
            if not f.get("ci"):
                errores.append("El CI es obligatorio para pacientes.")
            else:
                existente = Paciente.query.filter_by(ci=f["ci"].strip()).first()
                if existente and existente.usuario_id:
                    errores.append("Ese paciente ya tiene una cuenta.")
        if errores:
            for e in errores:
                flash(e, "error")
        else:
            u = Usuario(email=email, rol=rol, nombre=f["nombre"].strip(), telefono=f.get("telefono"),
                        especialidad=f.get("especialidad") if rol == "doctor" else None)
            u.set_password(f["password"])
            db.session.add(u)
            if rol == "paciente":
                if existente:
                    existente.usuario = u
                else:
                    partes = u.nombre.split(" ", 1)
                    db.session.add(Paciente(usuario=u, nombres=partes[0], apellidos=partes[1] if len(partes) > 1 else "",
                                            ci=f["ci"].strip(), telefono=u.telefono))
            registrar(f"Creó la cuenta de {ROLES[rol].lower()} {u.nombre}", "usuarios")
            db.session.commit()
            flash("Usuario creado.", "success")
            return redirect(url_for("admin.usuarios"))
    pre = request.args.get("paciente", type=int)
    p = db.session.get(Paciente, pre) if pre else None
    return render_template("admin/usuario_form.html", u=None, f=f, hay_doctor=hay_doctor, pre=p)


@bp.route("/usuarios/<int:uid>/editar", methods=["GET", "POST"])
def usuario_editar(uid):
    u = db.session.get(Usuario, uid) or abort(404)
    if request.method == "POST":
        f = request.form
        email = f.get("email", "").strip().lower()
        if Usuario.query.filter(Usuario.email == email, Usuario.id != u.id).first():
            flash("Ese correo ya está en uso.", "error")
        else:
            u.nombre, u.email, u.telefono = f.get("nombre", u.nombre).strip(), email or u.email, f.get("telefono")
            if u.rol == "doctor":
                u.especialidad = f.get("especialidad")
            if u.id != current_user.id:
                u.activo = bool(f.get("activo"))
            if f.get("password"):
                if len(f["password"]) < 6:
                    flash("La contraseña debe tener al menos 6 caracteres.", "error")
                    return render_template("admin/usuario_form.html", u=u, f=f, hay_doctor=True, pre=None)
                u.set_password(f["password"])
            registrar(f"Editó la cuenta de {u.nombre}", "usuarios")
            db.session.commit()
            flash("Usuario actualizado.", "success")
            return redirect(url_for("admin.usuarios"))
    return render_template("admin/usuario_form.html", u=u, f={}, hay_doctor=True, pre=None)


@bp.route("/usuarios/<int:uid>/estado", methods=["POST"])
def usuario_estado(uid):
    u = db.session.get(Usuario, uid) or abort(404)
    if u.id == current_user.id:
        flash("No puedes desactivar tu propia cuenta.", "error")
    else:
        u.activo = not u.activo
        registrar(f"{'Activó' if u.activo else 'Desactivó'} la cuenta de {u.nombre}", "usuarios")
        db.session.commit()
        flash(f"Cuenta {'activada' if u.activo else 'desactivada'}.", "success")
    return redirect(request.referrer or url_for("admin.usuarios"))


@bp.route("/usuarios/<int:uid>/restablecer", methods=["POST"])
def usuario_restablecer(uid):
    u = db.session.get(Usuario, uid) or abort(404)
    temporal = secrets.token_hex(3) + "A1"
    u.set_password(temporal)
    registrar(f"Restableció la contraseña de {u.nombre}", "usuarios")
    db.session.commit()
    flash(f"Contraseña temporal para {u.email}: {temporal}  (compártela de forma segura)", "success")
    return redirect(request.referrer or url_for("admin.usuarios"))


@bp.route("/usuarios/<int:uid>/eliminar", methods=["POST"])
def usuario_eliminar(uid):
    u = db.session.get(Usuario, uid) or abort(404)
    if u.id == current_user.id or u.rol == "doctor":
        flash("Esta cuenta no se puede eliminar (puedes desactivarla).", "error")
    else:
        if u.paciente:
            u.paciente.usuario = None  # el expediente clínico se conserva
        Actividad.query.filter_by(usuario_id=u.id).update({"usuario_id": None})
        registrar(f"Eliminó la cuenta de {u.nombre} ({u.email})", "usuarios")
        db.session.delete(u)
        db.session.commit()
        flash("Cuenta eliminada. El expediente clínico se conserva.", "success")
    return redirect(url_for("admin.usuarios"))



@bp.route("/pacientes")
def pacientes():
    q = request.args.get("q", "").strip()
    query = Paciente.query
    if q:
        like = f"%{q}%"
        query = query.filter(or_(Paciente.nombres.ilike(like), Paciente.apellidos.ilike(like), Paciente.ci.ilike(like)))
    page = query.order_by(Paciente.creado.desc()).paginate(page=request.args.get("page", 1, type=int), per_page=12, error_out=False)
    return render_template("admin/pacientes.html", page=page, q=q)


@bp.route("/pacientes/<int:pid>/estado", methods=["POST"])
def paciente_estado(pid):
    p = db.session.get(Paciente, pid) or abort(404)
    p.activo = not p.activo
    registrar(f"{'Activó' if p.activo else 'Desactivó'} al paciente {p.nombre_completo}", "pacientes")
    db.session.commit()
    flash("Estado del paciente actualizado.", "success")
    return redirect(request.referrer or url_for("admin.pacientes"))



@bp.route("/citas")
def citas():
    estado = request.args.get("estado", "")
    desde = parse_fecha(request.args.get("desde"))
    hasta = parse_fecha(request.args.get("hasta"))
    query = Cita.query.join(Paciente)
    if estado:
        query = query.filter(Cita.estado == estado)
    if desde:
        query = query.filter(Cita.fecha >= desde)
    if hasta:
        query = query.filter(Cita.fecha <= hasta)
    page = query.order_by(Cita.fecha.desc(), Cita.hora).paginate(page=request.args.get("page", 1, type=int), per_page=15, error_out=False)
    return render_template("admin/citas.html", page=page, estado=estado, desde=desde, hasta=hasta)


@bp.route("/citas/<int:cid>/estado", methods=["POST"])
def cita_estado(cid):
    c = db.session.get(Cita, cid) or abort(404)
    c.estado = request.form.get("estado", c.estado)
    registrar(f"Cambió la cita de {c.paciente.nombre_completo} a '{ESTADOS_CITA[c.estado][0]}'", "agenda")
    db.session.commit()
    flash("Cita actualizada.", "success")
    return redirect(request.referrer or url_for("admin.citas"))



@bp.route("/reportes")
def reportes():
    citas = Cita.query.all()
    tratamientos = Tratamiento.query.all()
    por_area = Counter(c.area or "Sin área" for c in citas if c.estado != "cancelada")
    por_estado = Counter(c.estado for c in citas)
    trat_estado = Counter(t.estado for t in tratamientos)
    trat_area = Counter(t.area or "—" for t in tratamientos)
    ingresos = sum(t.costo or 0 for t in tratamientos if t.estado == "completado")
    proyectado = sum(t.costo or 0 for t in tratamientos if t.estado in ("planificado", "en_curso"))
    pacientes = Paciente.query.all()
    sexo = Counter(p.sexo or "?" for p in pacientes)
    rangos = Counter()
    for p in pacientes:
        e = p.edad
        rangos["Sin dato" if e is None else "0-12" if e <= 12 else "13-17" if e <= 17 else "18-39" if e <= 39 else "40-59" if e <= 59 else "60+"] += 1
    asistencia = (por_estado.get("atendida", 0) / max(1, por_estado.get("atendida", 0) + por_estado.get("cancelada", 0))) * 100
    return render_template("admin/reportes.html", meses=_citas_por_mes(12), por_area=por_area.most_common(),
                           por_estado=por_estado, trat_estado=trat_estado, trat_area=trat_area.most_common(),
                           ingresos=ingresos, proyectado=proyectado, sexo=sexo, rangos=rangos,
                           total_citas=len(citas), asistencia=asistencia,
                           lista_pacientes=Paciente.query.order_by(Paciente.apellidos).all())


@bp.route("/reportes/<string:que>.csv")
def exportar(que):
    out = io.StringIO()
    w = csv.writer(out)
    if que == "citas":
        w.writerow(["Fecha", "Hora", "Paciente", "CI", "Área", "Motivo", "Estado"])
        for c in Cita.query.order_by(Cita.fecha.desc()).all():
            w.writerow([c.fecha.isoformat(), c.hora, c.paciente.nombre_completo, c.paciente.ci or "",
                        c.area or "", c.motivo or "", ESTADOS_CITA[c.estado][0]])
    elif que == "pacientes":
        w.writerow(["Apellidos", "Nombres", "CI", "Edad", "Sexo", "Teléfono", "Registrado", "Cuenta en línea", "Activo"])
        for p in Paciente.query.order_by(Paciente.apellidos).all():
            w.writerow([p.apellidos, p.nombres, p.ci or "", p.edad if p.edad is not None else "", p.sexo or "",
                        p.telefono or "", p.creado.date().isoformat(), "Sí" if p.usuario else "No", "Sí" if p.activo else "No"])
    else:
        abort(404)
    registrar(f"Exportó reporte de {que}", "reportes", commit=True)
    return Response("﻿" + out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename={que}_{date.today().isoformat()}.csv"})



@bp.route("/bitacora")
def bitacora():
    modulo = request.args.get("modulo", "")
    query = Actividad.query
    if modulo:
        query = query.filter_by(modulo=modulo)
    page = query.order_by(Actividad.fecha.desc()).paginate(page=request.args.get("page", 1, type=int), per_page=20, error_out=False)
    modulos = [m[0] for m in db.session.query(Actividad.modulo).distinct().all() if m[0]]
    return render_template("admin/bitacora.html", page=page, modulo=modulo, modulos=sorted(modulos))



CONFIG_CAMPOS = [
    ("clinica_nombre", "Nombre de la clínica", "Cristel"),
    ("clinica_subtitulo", "Subtítulo", "Odontología"),
    ("clinica_institucion", "Institución", "Clínica Odontológica · UPEA"),
    ("clinica_telefono", "Teléfono de contacto", "2-2840000"),
    ("clinica_whatsapp", "WhatsApp (solo números, con código de país)", "59170000000"),
    ("clinica_email", "Correo de contacto", "contacto@clinica.com"),
    ("clinica_direccion", "Dirección", "Av. Juan Pablo II, El Alto – La Paz"),
    ("clinica_horario", "Horario de atención", "Lunes a viernes 08:00–19:00 · Sábados 08:00–13:00"),
    ("clinica_facebook", "Enlace de Facebook", ""),
    ("clinica_instagram", "Enlace de Instagram", ""),
]


@bp.route("/configuracion", methods=["GET", "POST"])
def configuracion():
    if request.method == "POST":
        for k, _, _ in CONFIG_CAMPOS:
            Configuracion.set(k, request.form.get(k, "").strip())
        registrar("Actualizó la configuración de la clínica", "configuracion")
        db.session.commit()
        flash("Configuración guardada.", "success")
        return redirect(url_for("admin.configuracion"))
    valores = {k: Configuracion.get(k, d) for k, _, d in CONFIG_CAMPOS}
    return render_template("admin/configuracion.html", campos=CONFIG_CAMPOS, valores=valores)



@bp.route("/pacientes/<int:pid>/reporte")
def reporte_paciente(pid):
    from app.clinico.reportes import resumen
    p = db.session.get(Paciente, pid) or abort(404)
    registrar(f"Generó el reporte administrativo de {p.nombre_completo}", "reportes", commit=True)
    return render_template("clinico/reporte_paciente.html", p=p, r=resumen(p), modo="admin", completo=False,
                           volver=url_for("admin.pacientes"), csv_url=url_for("admin.reporte_csv", pid=p.id))


@bp.route("/pacientes/<int:pid>/reporte.csv")
def reporte_csv(pid):
    from app.clinico.reportes import csv_paciente
    return csv_paciente(db.session.get(Paciente, pid) or abort(404), clinico=False)
