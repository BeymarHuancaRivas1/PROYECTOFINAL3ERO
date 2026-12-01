from datetime import datetime, date

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app.extensions import db, login_manager

ROLES = {"admin": "Administrador", "doctor": "Odontólogo(a)", "paciente": "Paciente"}

AREAS = [
    "Historia Clínica", "Periodoncia", "Cirugía", "Operatoria", "Endodoncia",
    "Odontopediatría", "Prótesis Fija", "Prótesis Removible", "Ortodoncia", "Quirófano",
]

ESTADOS_CITA = {
    "pendiente": ("Por confirmar", "rose"),
    "confirmada": ("Confirmada", "green"),
    "espera": ("En espera", "amber"),
    "atendida": ("Atendida", "blue"),
    "cancelada": ("Cancelada", "gray"),
}

ESTADOS_TRATAMIENTO = {
    "planificado": ("Planificado", "amber"),
    "en_curso": ("En curso", "blue"),
    "completado": ("Completado", "green"),
    "suspendido": ("Suspendido", "gray"),
}


class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="paciente")
    nombre = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(30))
    especialidad = db.Column(db.String(120))  # solo doctor
    activo = db.Column(db.Boolean, default=True)
    creado = db.Column(db.DateTime, default=datetime.now)
    ultimo_acceso = db.Column(db.DateTime)

    paciente = db.relationship("Paciente", back_populates="usuario", uselist=False)

    def set_password(self, pw):
        self.password_hash = generate_password_hash(pw)

    def check_password(self, pw):
        return check_password_hash(self.password_hash, pw)

    @property
    def rol_nombre(self):
        return ROLES.get(self.rol, self.rol)

    @property
    def inicial(self):
        return (self.nombre or "?")[0].upper()

    def is_active(self):  # Flask-Login
        return bool(self.activo)


@login_manager.user_loader
def load_user(uid):
    return db.session.get(Usuario, int(uid))


class Paciente(db.Model):
    __tablename__ = "pacientes"
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), unique=True)
    nombres = db.Column(db.String(120), nullable=False)
    apellidos = db.Column(db.String(120), nullable=False)
    ci = db.Column(db.String(30), unique=True)
    fecha_nacimiento = db.Column(db.Date)
    sexo = db.Column(db.String(1))
    estado_civil = db.Column(db.String(30))
    grado_instruccion = db.Column(db.String(60))
    ocupacion = db.Column(db.String(80))
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(30))
    emergencia_contacto = db.Column(db.String(120))
    emergencia_telefono = db.Column(db.String(30))
    activo = db.Column(db.Boolean, default=True)
    creado = db.Column(db.DateTime, default=datetime.now)

    usuario = db.relationship("Usuario", back_populates="paciente")
    citas = db.relationship("Cita", back_populates="paciente", cascade="all, delete-orphan",
                            order_by="desc(Cita.fecha), desc(Cita.hora)")
    historias = db.relationship("HistoriaClinica", back_populates="paciente",
                                cascade="all, delete-orphan", order_by="desc(HistoriaClinica.fecha)")
    fichas = db.relationship("FichaAdmision", back_populates="paciente",
                             cascade="all, delete-orphan", order_by="desc(FichaAdmision.fecha)")
    evoluciones = db.relationship("Evolucion", back_populates="paciente",
                                  cascade="all, delete-orphan", order_by="desc(Evolucion.fecha)")
    tratamientos = db.relationship("Tratamiento", back_populates="paciente",
                                   cascade="all, delete-orphan", order_by="desc(Tratamiento.creado)")
    odontograma = db.relationship("Odontograma", back_populates="paciente", uselist=False,
                                  cascade="all, delete-orphan")

    @property
    def nombre_completo(self):
        return f"{self.nombres} {self.apellidos}"

    @property
    def inicial(self):
        return self.nombres[0].upper() if self.nombres else "?"

    @property
    def edad(self):
        if not self.fecha_nacimiento:
            return None
        h = date.today()
        n = self.fecha_nacimiento
        return h.year - n.year - ((h.month, h.day) < (n.month, n.day))

    @property
    def ultima_atencion(self):
        atendidas = [c for c in self.citas if c.estado == "atendida"]
        return atendidas[0].fecha if atendidas else None

    @property
    def ci_oculto(self):
        if not self.ci:
            return "—"
        return f"CI •••• {self.ci[-3:]}"


class Cita(db.Model):
    __tablename__ = "citas"
    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.String(5), nullable=False)  # "09:30"
    duracion = db.Column(db.Integer, default=30)
    motivo = db.Column(db.String(200))
    area = db.Column(db.String(60))
    estado = db.Column(db.String(20), default="pendiente")
    notas = db.Column(db.Text)
    solicitada_por_paciente = db.Column(db.Boolean, default=False)
    creado = db.Column(db.DateTime, default=datetime.now)

    paciente = db.relationship("Paciente", back_populates="citas")

    @property
    def estado_label(self):
        return ESTADOS_CITA.get(self.estado, (self.estado, "gray"))


class HistoriaClinica(db.Model):
   
    __tablename__ = "historias"
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(20))
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    fecha = db.Column(db.Date, default=date.today)
    area = db.Column(db.String(60), default="Historia Clínica")
    operador = db.Column(db.String(120))
    docente = db.Column(db.String(120))
    datos = db.Column(db.JSON, default=dict)
    odontograma = db.Column(db.JSON, default=dict)  # copia al momento de guardar
    creado = db.Column(db.DateTime, default=datetime.now)
    actualizado = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    paciente = db.relationship("Paciente", back_populates="historias")


class FichaAdmision(db.Model):

    __tablename__ = "fichas_admision"
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(20))
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    fecha = db.Column(db.Date, default=date.today)
    operador = db.Column(db.String(120))
    docente = db.Column(db.String(120))
    datos = db.Column(db.JSON, default=dict)
    odontograma = db.Column(db.JSON, default=dict)
    creado = db.Column(db.DateTime, default=datetime.now)

    paciente = db.relationship("Paciente", back_populates="fichas")


class Odontograma(db.Model):
  
    __tablename__ = "odontogramas"
    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), unique=True, nullable=False)
    datos = db.Column(db.JSON, default=dict)
    desdentado_total = db.Column(db.Boolean, default=False)
    observaciones = db.Column(db.Text)
    actualizado = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    paciente = db.relationship("Paciente", back_populates="odontograma")


class Evolucion(db.Model):
    __tablename__ = "evoluciones"
    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    fecha = db.Column(db.Date, default=date.today)
    pieza = db.Column(db.String(20))
    procedimiento = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text)
    indicaciones = db.Column(db.Text)
    creado = db.Column(db.DateTime, default=datetime.now)

    paciente = db.relationship("Paciente", back_populates="evoluciones")


class Tratamiento(db.Model):
    __tablename__ = "tratamientos"
    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    area = db.Column(db.String(60))
    pieza = db.Column(db.String(20))
    descripcion = db.Column(db.String(200), nullable=False)
    estado = db.Column(db.String(20), default="planificado")
    sesiones = db.Column(db.Integer, default=1)
    costo = db.Column(db.Float, default=0)
    creado = db.Column(db.DateTime, default=datetime.now)

    paciente = db.relationship("Paciente", back_populates="tratamientos")

    @property
    def estado_label(self):
        return ESTADOS_TRATAMIENTO.get(self.estado, (self.estado, "gray"))


class Actividad(db.Model):
   
    __tablename__ = "actividad"
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"))
    mensaje = db.Column(db.String(255), nullable=False)
    modulo = db.Column(db.String(40))
    fecha = db.Column(db.DateTime, default=datetime.now)

    usuario = db.relationship("Usuario")


class Configuracion(db.Model):
    __tablename__ = "configuracion"
    clave = db.Column(db.String(60), primary_key=True)
    valor = db.Column(db.String(500))

    @staticmethod
    def get(clave, defecto=""):
        c = db.session.get(Configuracion, clave)
        return c.valor if c else defecto

    @staticmethod
    def set(clave, valor):
        c = db.session.get(Configuracion, clave)
        if not c:
            c = Configuracion(clave=clave)
            db.session.add(c)
        c.valor = valor
