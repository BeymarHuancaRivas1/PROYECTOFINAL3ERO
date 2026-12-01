

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;



CREATE TABLE public.actividad (
    id integer NOT NULL,
    usuario_id integer,
    mensaje character varying(255) NOT NULL,
    modulo character varying(40),
    fecha timestamp without time zone
);




CREATE SEQUENCE public.actividad_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;




ALTER SEQUENCE public.actividad_id_seq OWNED BY public.actividad.id;




CREATE TABLE public.citas (
    id integer NOT NULL,
    paciente_id integer NOT NULL,
    fecha date NOT NULL,
    hora character varying(5) NOT NULL,
    duracion integer,
    motivo character varying(200),
    area character varying(60),
    estado character varying(20),
    notas text,
    solicitada_por_paciente boolean,
    creado timestamp without time zone
);



CREATE SEQUENCE public.citas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;




ALTER SEQUENCE public.citas_id_seq OWNED BY public.citas.id;




CREATE TABLE public.configuracion (
    clave character varying(60) NOT NULL,
    valor character varying(500)
);




CREATE TABLE public.evoluciones (
    id integer NOT NULL,
    paciente_id integer NOT NULL,
    fecha date,
    pieza character varying(20),
    procedimiento character varying(150) NOT NULL,
    descripcion text,
    indicaciones text,
    creado timestamp without time zone
);




CREATE SEQUENCE public.evoluciones_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;



ALTER SEQUENCE public.evoluciones_id_seq OWNED BY public.evoluciones.id;




CREATE TABLE public.fichas_admision (
    id integer NOT NULL,
    numero character varying(20),
    paciente_id integer NOT NULL,
    fecha date,
    operador character varying(120),
    docente character varying(120),
    datos json,
    odontograma json,
    creado timestamp without time zone
);


CREATE SEQUENCE public.fichas_admision_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.fichas_admision_id_seq OWNED BY public.fichas_admision.id;



CREATE TABLE public.historias (
    id integer NOT NULL,
    numero character varying(20),
    paciente_id integer NOT NULL,
    fecha date,
    area character varying(60),
    operador character varying(120),
    docente character varying(120),
    datos json,
    odontograma json,
    creado timestamp without time zone,
    actualizado timestamp without time zone
);



CREATE SEQUENCE public.historias_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.historias_id_seq OWNED BY public.historias.id;



CREATE TABLE public.odontogramas (
    id integer NOT NULL,
    paciente_id integer NOT NULL,
    datos json,
    desdentado_total boolean,
    observaciones text,
    actualizado timestamp without time zone
);


CREATE SEQUENCE public.odontogramas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;



ALTER SEQUENCE public.odontogramas_id_seq OWNED BY public.odontogramas.id;




CREATE TABLE public.pacientes (
    id integer NOT NULL,
    usuario_id integer,
    nombres character varying(120) NOT NULL,
    apellidos character varying(120) NOT NULL,
    ci character varying(30),
    fecha_nacimiento date,
    sexo character varying(1),
    estado_civil character varying(30),
    grado_instruccion character varying(60),
    ocupacion character varying(80),
    direccion character varying(200),
    telefono character varying(30),
    emergencia_contacto character varying(120),
    emergencia_telefono character varying(30),
    activo boolean,
    creado timestamp without time zone
);




CREATE SEQUENCE public.pacientes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;




ALTER SEQUENCE public.pacientes_id_seq OWNED BY public.pacientes.id;


CREATE TABLE public.tratamientos (
    id integer NOT NULL,
    paciente_id integer NOT NULL,
    area character varying(60),
    pieza character varying(20),
    descripcion character varying(200) NOT NULL,
    estado character varying(20),
    sesiones integer,
    costo double precision,
    creado timestamp without time zone
);




CREATE SEQUENCE public.tratamientos_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;



ALTER SEQUENCE public.tratamientos_id_seq OWNED BY public.tratamientos.id;



CREATE TABLE public.usuarios (
    id integer NOT NULL,
    email character varying(120) NOT NULL,
    password_hash character varying(256) NOT NULL,
    rol character varying(20) NOT NULL,
    nombre character varying(120) NOT NULL,
    telefono character varying(30),
    especialidad character varying(120),
    activo boolean,
    creado timestamp without time zone,
    ultimo_acceso timestamp without time zone
);



CREATE SEQUENCE public.usuarios_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;




ALTER SEQUENCE public.usuarios_id_seq OWNED BY public.usuarios.id;



ALTER TABLE ONLY public.actividad ALTER COLUMN id SET DEFAULT nextval('public.actividad_id_seq'::regclass);

ALTER TABLE ONLY public.citas ALTER COLUMN id SET DEFAULT nextval('public.citas_id_seq'::regclass);


ALTER TABLE ONLY public.evoluciones ALTER COLUMN id SET DEFAULT nextval('public.evoluciones_id_seq'::regclass);



ALTER TABLE ONLY public.fichas_admision ALTER COLUMN id SET DEFAULT nextval('public.fichas_admision_id_seq'::regclass);


ALTER TABLE ONLY public.historias ALTER COLUMN id SET DEFAULT nextval('public.historias_id_seq'::regclass);



ALTER TABLE ONLY public.odontogramas ALTER COLUMN id SET DEFAULT nextval('public.odontogramas_id_seq'::regclass);




ALTER TABLE ONLY public.pacientes ALTER COLUMN id SET DEFAULT nextval('public.pacientes_id_seq'::regclass);




ALTER TABLE ONLY public.tratamientos ALTER COLUMN id SET DEFAULT nextval('public.tratamientos_id_seq'::regclass);



ALTER TABLE ONLY public.usuarios ALTER COLUMN id SET DEFAULT nextval('public.usuarios_id_seq'::regclass);



INSERT INTO public.actividad VALUES (1, 2, 'Registró una historia clínica para Ana Flores', 'historias', '2026-11-29 14:48:12.471263');
INSERT INTO public.actividad VALUES (2, 1, 'Nueva cita agendada para Pablo Lima', 'agenda', '2026-11-29 14:25:12.471292');
INSERT INTO public.actividad VALUES (3, 3, 'Ana Flores inició sesión', 'acceso', '2026-11-29 12:00:12.471302');




INSERT INTO public.citas VALUES (1, 1, '2026-11-23', '09:00', 30, 'Limpieza', 'Periodoncia', 'confirmada', NULL, false, '2026-11-29 15:00:12.477138');
INSERT INTO public.citas VALUES (2, 2, '2026-11-24', '10:30', 30, 'Control', 'Operatoria', 'espera', NULL, false, '2026-11-29 15:00:12.477141');
INSERT INTO public.citas VALUES (3, 3, '2026-11-25', '11:30', 30, 'Periodoncia', 'Periodoncia', 'confirmada', NULL, false, '2026-11-29 15:00:12.477141');
INSERT INTO public.citas VALUES (4, 4, '2026-11-26', '14:00', 30, 'Evaluación', 'Historia Clínica', 'pendiente', NULL, false, '2026-11-29 15:00:12.477142');
INSERT INTO public.citas VALUES (5, 5, '2026-11-27', '15:30', 30, 'Control', 'Endodoncia', 'confirmada', NULL, false, '2026-11-29 15:00:12.477142');
INSERT INTO public.citas VALUES (6, 6, '2026-11-24', '16:00', 30, 'Revisión', 'Operatoria', 'pendiente', NULL, false, '2026-11-29 15:00:12.477143');
INSERT INTO public.citas VALUES (7, 3, '2026-11-29', '09:30', 30, 'Control de encías', 'Periodoncia', 'confirmada', NULL, false, '2026-11-29 15:00:12.477143');
INSERT INTO public.citas VALUES (8, 6, '2026-11-29', '11:00', 30, 'Evaluación inicial', 'Historia Clínica', 'pendiente', NULL, true, '2026-11-29 15:00:12.483134');
INSERT INTO public.citas VALUES (9, 1, '2026-11-24', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483731');
INSERT INTO public.citas VALUES (10, 2, '2026-11-20', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483733');
INSERT INTO public.citas VALUES (11, 3, '2026-11-16', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483733');
INSERT INTO public.citas VALUES (12, 4, '2026-11-12', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483733');
INSERT INTO public.citas VALUES (13, 5, '2026-11-08', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483734');
INSERT INTO public.citas VALUES (14, 6, '2026-11-04', '10:00', 30, 'Consulta', 'Historia Clínica', 'atendida', NULL, false, '2026-11-29 15:00:12.483734');
INSERT INTO public.citas VALUES (15, 1, '2026-12-08', '09:00', 30, 'Control y limpieza dental', 'Periodoncia', 'confirmada', NULL, false, '2026-11-29 15:00:12.483735');




INSERT INTO public.evoluciones VALUES (1, 1, '2026-11-24', '—', 'Evaluación inicial', 'Se completa historia clínica y odontograma.', 'Uso de hilo dental diario.', '2026-11-29 15:00:12.485146');
INSERT INTO public.evoluciones VALUES (2, 1, '2026-09-30', '36', 'Control endodoncia', 'Pieza asintomática, sin signos de reinfección.', NULL, '2026-11-29 15:00:12.485149');



INSERT INTO public.fichas_admision VALUES (1, '6323', 6, '2026-11-04', NULL, 'Dr. Andrés Mamani', '{"motivo": "Quiero que me limpien los dientes", "enfermedad_actual": "Paciente refiere no presentar odontalgia. Frecuencia de cepillado 1 vez al d\u00eda.", "estado_fisico": "Bueno", "peso": "78", "temperatura": "36.5", "pulso": "74", "presion": "97/55", "fr": "18", "asimetria": "NO", "cambio_color": "NO", "abultamiento": "NO", "ganglios": "No palpables", "atm_ruidos": "SI", "atm_tipo": "Unilaterales", "atm_obs": "Chasquidos", "mucosa_bucal": "Sin alteraciones aparentes", "mucosa_gingival": "Con alteraciones", "calculos": "NO", "diagnostico": "Patolog\u00eda periodontal", "area_derivada": ["Periodoncia"]}', '{}', '2026-11-29 15:00:12.486339');



INSERT INTO public.historias VALUES (1, '3139', 1, '2026-11-24', 'Historia Clínica', 'Univ. J. Condori', 'Dr. Andrés Mamani', '{"motivo": "Control y limpieza dental", "enfermedad_actual": "Paciente refiere sensibilidad al fr\u00edo en pieza 16 desde hace dos semanas. Cepillado 2 veces al d\u00eda.", "ap": {"0": {"sn": "NO", "obs": "", "fam": ""}, "2": {"sn": "NO", "obs": "", "fam": "Madre hipertensa"}}, "preguntas": {"1": {"sn": "NO", "obs": ""}}, "estado_salud": "Bueno", "estado_nutricional": "Normal", "hidratacion": "Normohidrataci\u00f3n", "peso": "58", "talla": "1.60", "temperatura": "36.5", "pulso": "72", "presion": "120/80", "fr": "18", "perfil": "Recto", "higiene": "Regular", "alergia_anestesia": "NO", "dieta": ["Balanceada"], "gl_0": "Permeable", "gl_1": "Permeable", "gl_2": "Permeable", "gl_3": "Permeable", "diagnostico": "Caries dental en pieza 16 (oclusal y mesial). Gingivitis leve asociada a placa.", "plan": "Profilaxis y destartraje. Restauraci\u00f3n con resina en pieza 16. Control en 6 meses.", "derivacion": ["Periodoncia", "Operatoria"]}', '{"16": {"estado": "", "caras": {"O": "caries", "M": "caries"}, "obs": "Caries oclusal profunda"}, "26": {"estado": "", "caras": {"O": "obturado"}, "obs": ""}, "36": {"estado": "endodoncia", "caras": {"O": "obturado", "D": "obturado"}, "obs": "Tratamiento de conducto 2024"}, "46": {"estado": "corona", "caras": {}, "obs": ""}, "18": {"estado": "ausente", "caras": {}, "obs": ""}, "38": {"estado": "extraccion", "caras": {}, "obs": "Tercer molar semi-incluido"}, "14": {"estado": "", "caras": {"V": "sellante"}, "obs": ""}}', '2026-11-29 15:00:12.487418', '2026-11-29 15:00:12.48742');



INSERT INTO public.odontogramas VALUES (1, 1, '{"16": {"estado": "", "caras": {"O": "caries", "M": "caries"}, "obs": "Caries oclusal profunda"}, "26": {"estado": "", "caras": {"O": "obturado"}, "obs": ""}, "36": {"estado": "endodoncia", "caras": {"O": "obturado", "D": "obturado"}, "obs": "Tratamiento de conducto 2024"}, "46": {"estado": "corona", "caras": {}, "obs": ""}, "18": {"estado": "ausente", "caras": {}, "obs": ""}, "38": {"estado": "extraccion", "caras": {}, "obs": "Tercer molar semi-incluido"}, "14": {"estado": "", "caras": {"V": "sellante"}, "obs": ""}}', false, 'Higiene regular. Control en 6 meses.', '2026-11-29 15:00:12.488338');


INSERT INTO public.pacientes VALUES (1, 3, 'Ana', 'Flores', '4567214', '1992-03-14', 'F', 'Soltera', 'Universitario', 'Contadora', 'El Alto, zona Villa Esperanza', '71234210', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.46867');
INSERT INTO public.pacientes VALUES (2, NULL, 'Carlos', 'Rojas', '5521582', '1985-07-02', 'M', 'Casado', 'Técnico', 'Electricista', 'El Alto, zona Villa Esperanza', '71891183', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.468673');
INSERT INTO public.pacientes VALUES (3, NULL, 'Elena', 'Quispe', '6012039', '1978-11-20', 'F', 'Casada', 'Secundaria', 'Comerciante', 'El Alto, zona Villa Esperanza', '62453021', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.468674');
INSERT INTO public.pacientes VALUES (4, NULL, 'Mateo', 'Vargas', '7311761', '2001-05-09', 'M', 'Soltero', 'Universitario', 'Estudiante', 'El Alto, zona Villa Esperanza', '77219904', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.468674');
INSERT INTO public.pacientes VALUES (5, NULL, 'Lucía', 'Soto', '8122443', '1996-01-30', 'F', 'Soltera', 'Universitario', 'Diseñadora', 'El Alto, zona Villa Esperanza', '63355821', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.468675');
INSERT INTO public.pacientes VALUES (6, NULL, 'Pablo', 'Lima', '3920887', '1969-09-12', 'M', 'Casado', 'Primaria', 'Sastre', 'El Alto, zona Villa Esperanza', '71122652', 'Familiar directo', '70011223', true, '2026-11-29 15:00:12.468675');



INSERT INTO public.tratamientos VALUES (1, 1, 'Periodoncia', '—', 'Profilaxis y destartraje', 'en_curso', 2, 150, '2026-11-29 15:00:12.489559');
INSERT INTO public.tratamientos VALUES (2, 1, 'Operatoria', '16', 'Restauración con resina (O-M)', 'planificado', 1, 200, '2026-11-29 15:00:12.489562');
INSERT INTO public.tratamientos VALUES (3, 1, 'Endodoncia', '36', 'Tratamiento de conducto', 'completado', 3, 600, '2026-11-29 15:00:12.489563');
INSERT INTO public.tratamientos VALUES (4, 6, 'Periodoncia', '—', 'Raspado y alisado radicular', 'planificado', 2, 250, '2026-11-29 15:00:12.489563');



INSERT INTO public.usuarios VALUES (1, 'admin@clinica.com', 'scrypt:32768:8:1$Fv9CJ2b7Jmqnnbwb$7d7e74c02afcde5266ea50cbe4fa6288526033246f88cff6408062b830c27ea975293592b4ba5b5e59c8db34e16cafcbab2e5bba485b0d1f91866f18986d4348', 'admin', 'Valeria Rocha', '70000001', NULL, true, '2026-11-29 15:00:12.465525', NULL);
INSERT INTO public.usuarios VALUES (2, 'doctor@clinica.com', 'scrypt:32768:8:1$5Uu4kqJVh99zHQTa$3e5b990acede74131070c2b7321df22431efae89c0388f94548b1d516edf198cbac394576fe19abd7028be5c6185ab12aa1ba1a0f39604ed36026e983d778eb8', 'doctor', 'Dr. Andrés Mamani', '70000002', 'Odontología general', true, '2026-11-29 15:00:12.465532', NULL);
INSERT INTO public.usuarios VALUES (3, 'paciente@clinica.com', 'scrypt:32768:8:1$ADvZbE0PPMxzyHmU$89682926ba39abce408ca2942bf84e375fcad235bbe4bae7e0cd42423bac9493eeed2b62c72778dc0df1aba970aa0e91e6f9b381db1efe17afc2226775294eba', 'paciente', 'Ana Flores', '71234210', NULL, true, '2026-11-29 15:00:12.465533', NULL);


SELECT pg_catalog.setval('public.actividad_id_seq', 3, true);


SELECT pg_catalog.setval('public.citas_id_seq', 15, true);



SELECT pg_catalog.setval('public.evoluciones_id_seq', 2, true);



SELECT pg_catalog.setval('public.fichas_admision_id_seq', 1, true);




SELECT pg_catalog.setval('public.historias_id_seq', 1, true);




SELECT pg_catalog.setval('public.odontogramas_id_seq', 1, true);



SELECT pg_catalog.setval('public.pacientes_id_seq', 6, true);



SELECT pg_catalog.setval('public.tratamientos_id_seq', 4, true);



SELECT pg_catalog.setval('public.usuarios_id_seq', 3, true);



ALTER TABLE ONLY public.actividad
    ADD CONSTRAINT actividad_pkey PRIMARY KEY (id);



ALTER TABLE ONLY public.citas
    ADD CONSTRAINT citas_pkey PRIMARY KEY (id);


ALTER TABLE ONLY public.configuracion
    ADD CONSTRAINT configuracion_pkey PRIMARY KEY (clave);



ALTER TABLE ONLY public.evoluciones
    ADD CONSTRAINT evoluciones_pkey PRIMARY KEY (id);


ALTER TABLE ONLY public.fichas_admision
    ADD CONSTRAINT fichas_admision_pkey PRIMARY KEY (id);


ALTER TABLE ONLY public.historias
    ADD CONSTRAINT historias_pkey PRIMARY KEY (id);



ALTER TABLE ONLY public.odontogramas
    ADD CONSTRAINT odontogramas_paciente_id_key UNIQUE (paciente_id);



ALTER TABLE ONLY public.odontogramas
    ADD CONSTRAINT odontogramas_pkey PRIMARY KEY (id);



ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT pacientes_ci_key UNIQUE (ci);

ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT pacientes_pkey PRIMARY KEY (id);



ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT pacientes_usuario_id_key UNIQUE (usuario_id);


ALTER TABLE ONLY public.tratamientos
    ADD CONSTRAINT tratamientos_pkey PRIMARY KEY (id);


ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_pkey PRIMARY KEY (id);

CREATE UNIQUE INDEX ix_usuarios_email ON public.usuarios USING btree (email);


ALTER TABLE ONLY public.actividad
    ADD CONSTRAINT actividad_usuario_id_fkey FOREIGN KEY (usuario_id) REFERENCES public.usuarios(id);


ALTER TABLE ONLY public.citas
    ADD CONSTRAINT citas_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);



ALTER TABLE ONLY public.evoluciones
    ADD CONSTRAINT evoluciones_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);



ALTER TABLE ONLY public.fichas_admision
    ADD CONSTRAINT fichas_admision_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);


ALTER TABLE ONLY public.historias
    ADD CONSTRAINT historias_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);



ALTER TABLE ONLY public.odontogramas
    ADD CONSTRAINT odontogramas_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);


ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT pacientes_usuario_id_fkey FOREIGN KEY (usuario_id) REFERENCES public.usuarios(id);


ALTER TABLE ONLY public.tratamientos
    ADD CONSTRAINT tratamientos_paciente_id_fkey FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);




