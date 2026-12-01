from datetime import datetime

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from app.extensions import db
from app.models import Usuario, Paciente, ROLES
from app.utils import registrar, parse_fecha

bp = Blueprint("auth", __name__, template_folder="templates")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for(f"{current_user.rol}.inicio"))
    rol = request.values.get("rol", "paciente")
    if rol not in ROLES:
        rol = "paciente"

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        pw = request.form.get("password", "")
        u = Usuario.query.filter_by(email=email).first()
        if not u or not u.check_password(pw):
            flash("Correo o contraseña incorrectos.", "error")
        elif u.rol != rol:
            flash(f"Esta cuenta pertenece al acceso de {u.rol_nombre}. Selecciona la pestaña correcta.", "error")
        elif not u.activo:
            flash("Tu cuenta está desactivada. Comunícate con la administración.", "error")
        else:
            login_user(u, remember=bool(request.form.get("recordar")))
            u.ultimo_acceso = datetime.now()
            registrar(f"{u.nombre} inició sesión", "acceso", commit=True)
            destino = request.args.get("next")
            if destino and destino.startswith("/"):
                return redirect(destino)
            return redirect(url_for(f"{u.rol}.inicio"))
    return render_template("auth/login.html", rol=rol)


@bp.route("/registro", methods=["GET", "POST"])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    f = request.form
    if request.method == "POST":
        email = f.get("email", "").strip().lower()
        ci = f.get("ci", "").strip()
        errores = []
        if not all([f.get("nombres"), f.get("apellidos"), ci, email, f.get("password")]):
            errores.append("Completa todos los campos obligatorios.")
        if len(f.get("password", "")) < 6:
            errores.append("La contraseña debe tener al menos 6 caracteres.")
        if f.get("password") != f.get("password2"):
            errores.append("Las contraseñas no coinciden.")
        if Usuario.query.filter_by(email=email).first():
            errores.append("Ya existe una cuenta con ese correo.")
        existente = Paciente.query.filter_by(ci=ci).first() if ci else None
        if existente and existente.usuario_id:
            errores.append("Ya existe una cuenta asociada a ese número de CI.")
        if errores:
            for e in errores:
                flash(e, "error")
            return render_template("auth/registro.html", f=f)

        u = Usuario(email=email, rol="paciente", nombre=f"{f['nombres'].strip()} {f['apellidos'].strip()}",
                    telefono=f.get("telefono"))
        u.set_password(f["password"])
        db.session.add(u)
        if existente: 
            existente.usuario = u
        else:
            db.session.add(Paciente(usuario=u, nombres=f["nombres"].strip(), apellidos=f["apellidos"].strip(),
                                    ci=ci, telefono=f.get("telefono"), sexo=f.get("sexo") or None,
                                    fecha_nacimiento=parse_fecha(f.get("fecha_nacimiento"))))
        registrar(f"Nuevo paciente registrado en línea: {u.nombre}", "acceso")
        db.session.commit()
        login_user(u)
        flash("¡Bienvenido(a)! Tu cuenta fue creada correctamente.", "success")
        return redirect(url_for("paciente.inicio"))
    return render_template("auth/registro.html", f={})


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))


@bp.route("/cuenta", methods=["GET", "POST"])
@login_required
def cuenta():
    if request.method == "POST":
        actual, nueva, nueva2 = (request.form.get(k, "") for k in ("actual", "nueva", "nueva2"))
        if not current_user.check_password(actual):
            flash("La contraseña actual no es correcta.", "error")
        elif len(nueva) < 6:
            flash("La nueva contraseña debe tener al menos 6 caracteres.", "error")
        elif nueva != nueva2:
            flash("Las contraseñas no coinciden.", "error")
        else:
            current_user.set_password(nueva)
            registrar(f"{current_user.nombre} cambió su contraseña", "acceso")
            db.session.commit()
            flash("Contraseña actualizada.", "success")
            return redirect(url_for("auth.cuenta"))
    return render_template("auth/cuenta.html")
