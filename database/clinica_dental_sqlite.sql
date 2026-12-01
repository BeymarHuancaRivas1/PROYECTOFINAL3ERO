
BEGIN TRANSACTION;
CREATE TABLE actividad (
	id INTEGER NOT NULL, 
	usuario_id INTEGER, 
	mensaje VARCHAR(255) NOT NULL, 
	modulo VARCHAR(40), 
	fecha DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(usuario_id) REFERENCES usuarios (id)
);
INSERT INTO "actividad" VALUES(1,2,'Registró una historia clínica para Ana Flores','historias','2026-11-29 14:48:27.534396');
INSERT INTO "actividad" VALUES(2,1,'Nueva cita agendada para Pablo Lima','agenda','2026-11-29 14:25:27.534422');
INSERT INTO "actividad" VALUES(3,3,'Ana Flores inició sesión','acceso','2026-11-29 12:00:27.534430');
INSERT INTO "actividad" VALUES(4,2,'Dr. Andrés Mamani inició sesión','acceso','2026-11-29 20:17:53.895114');
INSERT INTO "actividad" VALUES(5,1,'Valeria Rocha inició sesión','acceso','2026-11-29 20:17:59.241726');
CREATE TABLE citas (
	id INTEGER NOT NULL, 
	paciente_id INTEGER NOT NULL, 
	fecha DATE NOT NULL, 
	hora VARCHAR(5) NOT NULL, 
	duracion INTEGER, 
	motivo VARCHAR(200), 
	area VARCHAR(60), 
	estado VARCHAR(20), 
	notas TEXT, 
	solicitada_por_paciente BOOLEAN, 
	creado DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "citas" VALUES(1,1,'2026-11-23','09:00',30,'Limpieza','Periodoncia','confirmada',NULL,0,'2026-11-29 15:00:27.538840');
INSERT INTO "citas" VALUES(2,2,'2026-11-24','10:30',30,'Control','Operatoria','espera',NULL,0,'2026-11-29 15:00:27.538844');
INSERT INTO "citas" VALUES(3,3,'2026-11-25','11:30',30,'Periodoncia','Periodoncia','confirmada',NULL,0,'2026-11-29 15:00:27.538844');
INSERT INTO "citas" VALUES(4,4,'2026-11-26','14:00',30,'Evaluación','Historia Clínica','pendiente',NULL,0,'2026-11-29 15:00:27.538845');
INSERT INTO "citas" VALUES(5,5,'2026-11-27','15:30',30,'Control','Endodoncia','confirmada',NULL,0,'2026-11-29 15:00:27.538845');
INSERT INTO "citas" VALUES(6,6,'2026-11-24','16:00',30,'Revisión','Operatoria','pendiente',NULL,0,'2026-11-29 15:00:27.538846');
INSERT INTO "citas" VALUES(7,3,'2026-11-29','09:30',30,'Control de encías','Periodoncia','confirmada',NULL,0,'2026-11-29 15:00:27.538846');
INSERT INTO "citas" VALUES(8,6,'2026-11-29','11:00',30,'Evaluación inicial','Historia Clínica','pendiente',NULL,1,'2026-11-29 15:00:27.539448');
INSERT INTO "citas" VALUES(9,1,'2026-11-24','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539644');
INSERT INTO "citas" VALUES(10,2,'2026-11-20','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539645');
INSERT INTO "citas" VALUES(11,3,'2026-11-16','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539645');
INSERT INTO "citas" VALUES(12,4,'2026-11-12','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539645');
INSERT INTO "citas" VALUES(13,5,'2026-11-08','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539646');
INSERT INTO "citas" VALUES(14,6,'2026-11-04','10:00',30,'Consulta','Historia Clínica','atendida',NULL,0,'2026-11-29 15:00:27.539646');
INSERT INTO "citas" VALUES(15,1,'2026-12-08','09:00',30,'Control y limpieza dental','Periodoncia','confirmada',NULL,0,'2026-11-29 15:00:27.539647');
INSERT INTO "citas" VALUES(16,7,'2026-07-02','08:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.680681');
INSERT INTO "citas" VALUES(17,7,'2026-07-09','10:00',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.680686');
INSERT INTO "citas" VALUES(18,7,'2026-11-30','11:00',30,'Control','Periodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.681276');
INSERT INTO "citas" VALUES(19,8,'2026-07-06','09:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.681507');
INSERT INTO "citas" VALUES(20,8,'2026-07-14','10:30',30,'Dolor al comer dulce','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.681510');
INSERT INTO "citas" VALUES(21,8,'2026-12-02','11:30',30,'Control','Operatoria','pendiente',NULL,1,'2026-11-29 20:17:53.681660');
INSERT INTO "citas" VALUES(22,9,'2026-07-10','09:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.681776');
INSERT INTO "citas" VALUES(23,9,'2026-07-19','11:00',30,'Dolor espontáneo intenso','Endodoncia','atendida',NULL,0,'2026-11-29 20:17:53.681777');
INSERT INTO "citas" VALUES(24,10,'2026-07-14','10:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.681778');
INSERT INTO "citas" VALUES(25,10,'2026-07-24','11:30',30,'Molestia en muela del juicio','Cirugía','atendida',NULL,0,'2026-11-29 20:17:53.681778');
INSERT INTO "citas" VALUES(26,10,'2026-12-07','14:30',30,'Control','Cirugía','pendiente',NULL,0,'2026-11-29 20:17:53.681948');
INSERT INTO "citas" VALUES(27,11,'2026-07-18','10:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682037');
INSERT INTO "citas" VALUES(28,11,'2026-07-29','14:00',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.682037');
INSERT INTO "citas" VALUES(29,11,'2026-12-08','15:00',30,'Control','Periodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.682127');
INSERT INTO "citas" VALUES(30,12,'2026-07-22','11:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682261');
INSERT INTO "citas" VALUES(31,12,'2026-07-29','14:30',30,'Diente fracturado','Prótesis Fija','atendida',NULL,0,'2026-11-29 20:17:53.682262');
INSERT INTO "citas" VALUES(32,13,'2026-07-26','11:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682263');
INSERT INTO "citas" VALUES(33,13,'2026-08-03','15:00',30,'Control del niño','Odontopediatría','atendida',NULL,0,'2026-11-29 20:17:53.682263');
INSERT INTO "citas" VALUES(34,13,'2026-12-12','16:00',30,'Control','Odontopediatría','confirmada',NULL,0,'2026-11-29 20:17:53.682372');
INSERT INTO "citas" VALUES(35,14,'2026-07-30','14:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682444');
INSERT INTO "citas" VALUES(36,14,'2026-08-08','15:30',30,'Control del niño','Odontopediatría','atendida',NULL,0,'2026-11-29 20:17:53.682445');
INSERT INTO "citas" VALUES(37,14,'2026-12-14','16:30',30,'Control','Odontopediatría','pendiente',NULL,0,'2026-11-29 20:17:53.682520');
INSERT INTO "citas" VALUES(38,15,'2026-08-03','14:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682597');
INSERT INTO "citas" VALUES(39,15,'2026-08-13','16:00',30,'Mancha en diente','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.682598');
INSERT INTO "citas" VALUES(40,16,'2026-08-07','15:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682598');
INSERT INTO "citas" VALUES(41,16,'2026-08-18','16:30',30,'Sangrado de encías','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.682599');
INSERT INTO "citas" VALUES(42,16,'2026-12-18','09:00',30,'Control','Periodoncia','pendiente',NULL,1,'2026-11-29 20:17:53.682693');
INSERT INTO "citas" VALUES(43,17,'2026-08-11','15:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682760');
INSERT INTO "citas" VALUES(44,17,'2026-08-18','08:30',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.682760');
INSERT INTO "citas" VALUES(45,17,'2026-11-30','09:30',30,'Control','Periodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.682838');
INSERT INTO "citas" VALUES(46,18,'2026-08-15','16:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682926');
INSERT INTO "citas" VALUES(47,18,'2026-08-23','09:00',30,'Dolor al comer dulce','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.682927');
INSERT INTO "citas" VALUES(48,19,'2026-08-19','16:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.682927');
INSERT INTO "citas" VALUES(49,19,'2026-08-28','09:30',30,'Dolor espontáneo intenso','Endodoncia','atendida',NULL,0,'2026-11-29 20:17:53.682928');
INSERT INTO "citas" VALUES(50,19,'2026-12-04','10:30',30,'Control','Endodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.683019');
INSERT INTO "citas" VALUES(51,20,'2026-08-23','08:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683085');
INSERT INTO "citas" VALUES(52,20,'2026-09-02','10:00',30,'Molestia en muela del juicio','Cirugía','atendida',NULL,0,'2026-11-29 20:17:53.683085');
INSERT INTO "citas" VALUES(53,20,'2026-12-07','11:00',30,'Control','Cirugía','pendiente',NULL,1,'2026-11-29 20:17:53.683185');
INSERT INTO "citas" VALUES(54,21,'2026-08-27','09:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683265');
INSERT INTO "citas" VALUES(55,21,'2026-09-07','10:30',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.683266');
INSERT INTO "citas" VALUES(56,22,'2026-08-31','09:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683267');
INSERT INTO "citas" VALUES(57,22,'2026-09-07','11:00',30,'Control del niño','Odontopediatría','atendida',NULL,0,'2026-11-29 20:17:53.683267');
INSERT INTO "citas" VALUES(58,22,'2026-12-10','14:00',30,'Control','Odontopediatría','pendiente',NULL,0,'2026-11-29 20:17:53.683363');
INSERT INTO "citas" VALUES(59,23,'2026-09-04','10:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683425');
INSERT INTO "citas" VALUES(60,23,'2026-09-12','11:30',30,'Faltan piezas','Prótesis Removible','atendida',NULL,0,'2026-11-29 20:17:53.683426');
INSERT INTO "citas" VALUES(61,23,'2026-12-12','14:30',30,'Control','Prótesis Removible','confirmada',NULL,0,'2026-11-29 20:17:53.683497');
INSERT INTO "citas" VALUES(62,24,'2026-09-08','10:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683569');
INSERT INTO "citas" VALUES(63,24,'2026-09-17','14:00',30,'Dientes apiñados','Ortodoncia','atendida',NULL,0,'2026-11-29 20:17:53.683570');
INSERT INTO "citas" VALUES(64,25,'2026-09-12','11:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683570');
INSERT INTO "citas" VALUES(65,25,'2026-09-22','14:30',30,'Mancha en diente','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.683571');
INSERT INTO "citas" VALUES(66,25,'2026-12-16','15:30',30,'Control','Operatoria','confirmada',NULL,0,'2026-11-29 20:17:53.683663');
INSERT INTO "citas" VALUES(67,26,'2026-09-16','11:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683736');
INSERT INTO "citas" VALUES(68,26,'2026-09-27','15:00',30,'Sangrado de encías','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.683738');
INSERT INTO "citas" VALUES(69,26,'2026-12-18','16:00',30,'Control','Periodoncia','pendiente',NULL,0,'2026-11-29 20:17:53.683825');
INSERT INTO "citas" VALUES(70,27,'2026-09-20','14:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683917');
INSERT INTO "citas" VALUES(71,27,'2026-09-27','15:30',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.683918');
INSERT INTO "citas" VALUES(72,28,'2026-09-24','14:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.683919');
INSERT INTO "citas" VALUES(73,28,'2026-10-02','16:00',30,'Dolor al comer dulce','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.683919');
INSERT INTO "citas" VALUES(74,28,'2026-12-02','08:30',30,'Control','Operatoria','pendiente',NULL,1,'2026-11-29 20:17:53.684021');
INSERT INTO "citas" VALUES(75,29,'2026-09-28','15:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684083');
INSERT INTO "citas" VALUES(76,29,'2026-10-07','16:30',30,'Dolor espontáneo intenso','Endodoncia','atendida',NULL,0,'2026-11-29 20:17:53.684084');
INSERT INTO "citas" VALUES(77,29,'2026-12-04','09:00',30,'Control','Endodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.684184');
INSERT INTO "citas" VALUES(78,30,'2026-10-02','15:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684265');
INSERT INTO "citas" VALUES(79,30,'2026-10-12','08:30',30,'Molestia en muela del juicio','Cirugía','atendida',NULL,0,'2026-11-29 20:17:53.684266');
INSERT INTO "citas" VALUES(80,31,'2026-10-06','16:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684266');
INSERT INTO "citas" VALUES(81,31,'2026-10-17','09:00',30,'Limpieza dental','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.684267');
INSERT INTO "citas" VALUES(82,31,'2026-12-08','10:00',30,'Control','Periodoncia','confirmada',NULL,0,'2026-11-29 20:17:53.684361');
INSERT INTO "citas" VALUES(83,32,'2026-10-10','16:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684421');
INSERT INTO "citas" VALUES(84,32,'2026-10-17','09:30',30,'Diente fracturado','Prótesis Fija','atendida',NULL,0,'2026-11-29 20:17:53.684422');
INSERT INTO "citas" VALUES(85,32,'2026-12-10','10:30',30,'Control','Prótesis Fija','pendiente',NULL,1,'2026-11-29 20:17:53.684493');
INSERT INTO "citas" VALUES(86,33,'2026-10-14','08:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684564');
INSERT INTO "citas" VALUES(87,33,'2026-10-22','10:00',30,'Faltan piezas','Prótesis Removible','atendida',NULL,0,'2026-11-29 20:17:53.684565');
INSERT INTO "citas" VALUES(88,34,'2026-10-18','09:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684565');
INSERT INTO "citas" VALUES(89,34,'2026-10-27','10:30',30,'Dientes apiñados','Ortodoncia','atendida',NULL,0,'2026-11-29 20:17:53.684566');
INSERT INTO "citas" VALUES(90,34,'2026-12-14','11:30',30,'Control','Ortodoncia','pendiente',NULL,0,'2026-11-29 20:17:53.684651');
INSERT INTO "citas" VALUES(91,35,'2026-10-22','09:30',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684714');
INSERT INTO "citas" VALUES(92,35,'2026-11-01','11:00',30,'Mancha en diente','Operatoria','atendida',NULL,0,'2026-11-29 20:17:53.684715');
INSERT INTO "citas" VALUES(93,35,'2026-12-16','14:00',30,'Control','Operatoria','confirmada',NULL,0,'2026-11-29 20:17:53.684783');
INSERT INTO "citas" VALUES(94,36,'2026-10-26','10:00',30,'Evaluación inicial','Historia Clínica','atendida',NULL,0,'2026-11-29 20:17:53.684849');
INSERT INTO "citas" VALUES(95,36,'2026-11-06','11:30',30,'Sangrado de encías','Periodoncia','atendida',NULL,0,'2026-11-29 20:17:53.684851');
CREATE TABLE configuracion (
	clave VARCHAR(60) NOT NULL, 
	valor VARCHAR(500), 
	PRIMARY KEY (clave)
);
CREATE TABLE evoluciones (
	id INTEGER NOT NULL, 
	paciente_id INTEGER NOT NULL, 
	fecha DATE, 
	pieza VARCHAR(20), 
	procedimiento VARCHAR(150) NOT NULL, 
	descripcion TEXT, 
	indicaciones TEXT, 
	creado DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "evoluciones" VALUES(1,1,'2026-11-24','—','Evaluación inicial','Se completa historia clínica y odontograma.','Uso de hilo dental diario.','2026-11-29 15:00:27.540370');
INSERT INTO "evoluciones" VALUES(2,1,'2026-09-30','36','Control endodoncia','Pieza asintomática, sin signos de reinfección.',NULL,'2026-11-29 15:00:27.540372');
INSERT INTO "evoluciones" VALUES(3,7,'2026-07-02','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686020');
INSERT INTO "evoluciones" VALUES(4,8,'2026-07-06','—','Evaluación inicial','Motivo de consulta: dolor al comer dulce. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686023');
INSERT INTO "evoluciones" VALUES(5,9,'2026-07-10','—','Evaluación inicial','Motivo de consulta: dolor espontáneo intenso. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686024');
INSERT INTO "evoluciones" VALUES(6,10,'2026-07-14','—','Evaluación inicial','Motivo de consulta: molestia en muela del juicio. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686024');
INSERT INTO "evoluciones" VALUES(7,11,'2026-07-18','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686024');
INSERT INTO "evoluciones" VALUES(8,12,'2026-07-22','—','Evaluación inicial','Motivo de consulta: diente fracturado. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686025');
INSERT INTO "evoluciones" VALUES(9,13,'2026-07-26','—','Evaluación inicial','Motivo de consulta: control del niño. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686025');
INSERT INTO "evoluciones" VALUES(10,14,'2026-07-30','—','Evaluación inicial','Motivo de consulta: control del niño. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686025');
INSERT INTO "evoluciones" VALUES(11,15,'2026-08-03','—','Evaluación inicial','Motivo de consulta: mancha en diente. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686025');
INSERT INTO "evoluciones" VALUES(12,16,'2026-08-07','—','Evaluación inicial','Motivo de consulta: sangrado de encías. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686026');
INSERT INTO "evoluciones" VALUES(13,17,'2026-08-11','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686026');
INSERT INTO "evoluciones" VALUES(14,18,'2026-08-15','—','Evaluación inicial','Motivo de consulta: dolor al comer dulce. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686026');
INSERT INTO "evoluciones" VALUES(15,19,'2026-08-19','—','Evaluación inicial','Motivo de consulta: dolor espontáneo intenso. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686027');
INSERT INTO "evoluciones" VALUES(16,20,'2026-08-23','—','Evaluación inicial','Motivo de consulta: molestia en muela del juicio. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686027');
INSERT INTO "evoluciones" VALUES(17,21,'2026-08-27','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686027');
INSERT INTO "evoluciones" VALUES(18,22,'2026-08-31','—','Evaluación inicial','Motivo de consulta: control del niño. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686028');
INSERT INTO "evoluciones" VALUES(19,23,'2026-09-04','—','Evaluación inicial','Motivo de consulta: faltan piezas. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686028');
INSERT INTO "evoluciones" VALUES(20,24,'2026-09-08','—','Evaluación inicial','Motivo de consulta: dientes apiñados. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686028');
INSERT INTO "evoluciones" VALUES(21,25,'2026-09-12','—','Evaluación inicial','Motivo de consulta: mancha en diente. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686029');
INSERT INTO "evoluciones" VALUES(22,26,'2026-09-16','—','Evaluación inicial','Motivo de consulta: sangrado de encías. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686029');
INSERT INTO "evoluciones" VALUES(23,27,'2026-09-20','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686029');
INSERT INTO "evoluciones" VALUES(24,28,'2026-09-24','—','Evaluación inicial','Motivo de consulta: dolor al comer dulce. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686030');
INSERT INTO "evoluciones" VALUES(25,29,'2026-09-28','—','Evaluación inicial','Motivo de consulta: dolor espontáneo intenso. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686030');
INSERT INTO "evoluciones" VALUES(26,30,'2026-10-02','—','Evaluación inicial','Motivo de consulta: molestia en muela del juicio. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686030');
INSERT INTO "evoluciones" VALUES(27,31,'2026-10-06','—','Evaluación inicial','Motivo de consulta: limpieza dental. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686030');
INSERT INTO "evoluciones" VALUES(28,32,'2026-10-10','—','Evaluación inicial','Motivo de consulta: diente fracturado. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686031');
INSERT INTO "evoluciones" VALUES(29,33,'2026-10-14','—','Evaluación inicial','Motivo de consulta: faltan piezas. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686031');
INSERT INTO "evoluciones" VALUES(30,34,'2026-10-18','—','Evaluación inicial','Motivo de consulta: dientes apiñados. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686031');
INSERT INTO "evoluciones" VALUES(31,35,'2026-10-22','—','Evaluación inicial','Motivo de consulta: mancha en diente. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686032');
INSERT INTO "evoluciones" VALUES(32,36,'2026-10-26','—','Evaluación inicial','Motivo de consulta: sangrado de encías. Se registra odontograma y plan de tratamiento.','Cepillado 3 veces al día y uso de hilo dental.','2026-11-29 20:17:53.686032');
CREATE TABLE fichas_admision (
	id INTEGER NOT NULL, 
	numero VARCHAR(20), 
	paciente_id INTEGER NOT NULL, 
	fecha DATE, 
	operador VARCHAR(120), 
	docente VARCHAR(120), 
	datos JSON, 
	odontograma JSON, 
	creado DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "fichas_admision" VALUES(1,'6323',6,'2026-11-04',NULL,'Dr. Andrés Mamani','{"motivo": "Quiero que me limpien los dientes", "enfermedad_actual": "Paciente refiere no presentar odontalgia. Frecuencia de cepillado 1 vez al d\u00eda.", "estado_fisico": "Bueno", "peso": "78", "temperatura": "36.5", "pulso": "74", "presion": "97/55", "fr": "18", "asimetria": "NO", "cambio_color": "NO", "abultamiento": "NO", "ganglios": "No palpables", "atm_ruidos": "SI", "atm_tipo": "Unilaterales", "atm_obs": "Chasquidos", "mucosa_bucal": "Sin alteraciones aparentes", "mucosa_gingival": "Con alteraciones", "calculos": "NO", "diagnostico": "Patolog\u00eda periodontal", "area_derivada": ["Periodoncia"]}','{}','2026-11-29 15:00:27.540998');
CREATE TABLE historias (
	id INTEGER NOT NULL, 
	numero VARCHAR(20), 
	paciente_id INTEGER NOT NULL, 
	fecha DATE, 
	area VARCHAR(60), 
	operador VARCHAR(120), 
	docente VARCHAR(120), 
	datos JSON, 
	odontograma JSON, 
	creado DATETIME, 
	actualizado DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "historias" VALUES(1,'3139',1,'2026-11-24','Historia Clínica','Univ. J. Condori','Dr. Andrés Mamani','{"motivo": "Control y limpieza dental", "enfermedad_actual": "Paciente refiere sensibilidad al fr\u00edo en pieza 16 desde hace dos semanas. Cepillado 2 veces al d\u00eda.", "ap": {"0": {"sn": "NO", "obs": "", "fam": ""}, "2": {"sn": "NO", "obs": "", "fam": "Madre hipertensa"}}, "preguntas": {"1": {"sn": "NO", "obs": ""}}, "estado_salud": "Bueno", "estado_nutricional": "Normal", "hidratacion": "Normohidrataci\u00f3n", "peso": "58", "talla": "1.60", "temperatura": "36.5", "pulso": "72", "presion": "120/80", "fr": "18", "perfil": "Recto", "higiene": "Regular", "alergia_anestesia": "NO", "dieta": ["Balanceada"], "gl_0": "Permeable", "gl_1": "Permeable", "gl_2": "Permeable", "gl_3": "Permeable", "diagnostico": "Caries dental en pieza 16 (oclusal y mesial). Gingivitis leve asociada a placa.", "plan": "Profilaxis y destartraje. Restauraci\u00f3n con resina en pieza 16. Control en 6 meses.", "derivacion": ["Periodoncia", "Operatoria"]}','{"16": {"estado": "", "caras": {"O": "caries", "M": "caries"}, "obs": "Caries oclusal profunda"}, "26": {"estado": "", "caras": {"O": "obturado"}, "obs": ""}, "36": {"estado": "endodoncia", "caras": {"O": "obturado", "D": "obturado"}, "obs": "Tratamiento de conducto 2024"}, "46": {"estado": "corona", "caras": {}, "obs": ""}, "18": {"estado": "ausente", "caras": {}, "obs": ""}, "38": {"estado": "extraccion", "caras": {}, "obs": "Tercer molar semi-incluido"}, "14": {"estado": "", "caras": {"V": "sellante"}, "obs": ""}}','2026-11-29 15:00:27.541673','2026-11-29 15:00:27.541675');
CREATE TABLE odontogramas (
	id INTEGER NOT NULL, 
	paciente_id INTEGER NOT NULL, 
	datos JSON, 
	desdentado_total BOOLEAN, 
	observaciones TEXT, 
	actualizado DATETIME, 
	PRIMARY KEY (id), 
	UNIQUE (paciente_id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "odontogramas" VALUES(1,1,'{"16": {"estado": "", "caras": {"O": "caries", "M": "caries"}, "obs": "Caries oclusal profunda"}, "26": {"estado": "", "caras": {"O": "obturado"}, "obs": ""}, "36": {"estado": "endodoncia", "caras": {"O": "obturado", "D": "obturado"}, "obs": "Tratamiento de conducto 2024"}, "46": {"estado": "corona", "caras": {}, "obs": ""}, "18": {"estado": "ausente", "caras": {}, "obs": ""}, "38": {"estado": "extraccion", "caras": {}, "obs": "Tercer molar semi-incluido"}, "14": {"estado": "", "caras": {"V": "sellante"}, "obs": ""}}',0,'Higiene regular. Control en 6 meses.','2026-11-29 15:00:27.542180');
CREATE TABLE pacientes (
	id INTEGER NOT NULL, 
	usuario_id INTEGER, 
	nombres VARCHAR(120) NOT NULL, 
	apellidos VARCHAR(120) NOT NULL, 
	ci VARCHAR(30), 
	fecha_nacimiento DATE, 
	sexo VARCHAR(1), 
	estado_civil VARCHAR(30), 
	grado_instruccion VARCHAR(60), 
	ocupacion VARCHAR(80), 
	direccion VARCHAR(200), 
	telefono VARCHAR(30), 
	emergencia_contacto VARCHAR(120), 
	emergencia_telefono VARCHAR(30), 
	activo BOOLEAN, 
	creado DATETIME, 
	PRIMARY KEY (id), 
	UNIQUE (usuario_id), 
	FOREIGN KEY(usuario_id) REFERENCES usuarios (id), 
	UNIQUE (ci)
);
INSERT INTO "pacientes" VALUES(1,3,'Ana','Flores','4567214','1992-03-14','F','Soltera','Universitario','Contadora','El Alto, zona Villa Esperanza','71234210','Familiar directo','70011223',1,'2026-11-29 15:00:27.533009');
INSERT INTO "pacientes" VALUES(2,NULL,'Carlos','Rojas','5521582','1985-07-02','M','Casado','Técnico','Electricista','El Alto, zona Villa Esperanza','71891183','Familiar directo','70011223',1,'2026-11-29 15:00:27.533012');
INSERT INTO "pacientes" VALUES(3,NULL,'Elena','Quispe','6012039','1978-11-20','F','Casada','Secundaria','Comerciante','El Alto, zona Villa Esperanza','62453021','Familiar directo','70011223',1,'2026-11-29 15:00:27.533012');
INSERT INTO "pacientes" VALUES(4,NULL,'Mateo','Vargas','7311761','2001-05-09','M','Soltero','Universitario','Estudiante','El Alto, zona Villa Esperanza','77219904','Familiar directo','70011223',1,'2026-11-29 15:00:27.533013');
INSERT INTO "pacientes" VALUES(5,NULL,'Lucía','Soto','8122443','1996-01-30','F','Soltera','Universitario','Diseñadora','El Alto, zona Villa Esperanza','63355821','Familiar directo','70011223',1,'2026-11-29 15:00:27.533013');
INSERT INTO "pacientes" VALUES(6,NULL,'Pablo','Lima','3920887','1969-09-12','M','Casado','Primaria','Sastre','El Alto, zona Villa Esperanza','71122652','Familiar directo','70011223',1,'2026-11-29 15:00:27.533013');
INSERT INTO "pacientes" VALUES(7,NULL,'María José','Mamani Choque','6834512','1990-04-18','F','Casada','Universitario','Profesora','El Alto, zona 16 de Julio','71548823','Familiar directo','73288451',1,'2026-05-13 00:00:00.000000');
INSERT INTO "pacientes" VALUES(8,NULL,'Jorge Luis','Condori Apaza','5938471','1983-08-25','M','Casado','Técnico','Mecánico','El Alto, Ciudad Satélite','72019934','Familiar directo','74399102',1,'2026-05-19 00:00:00.000000');
INSERT INTO "pacientes" VALUES(9,NULL,'Rosa','Huanca Laura','4721093','1975-02-03','F','Casada','Secundaria','Comerciante','El Alto, zona Ballivián','67012245','Familiar directo','75422107',1,'2026-05-25 00:00:00.000000');
INSERT INTO "pacientes" VALUES(10,NULL,'Diego','Ticona Patzi','9012387','2003-10-11','M','Soltero','Universitario','Estudiante','El Alto, Villa Adela','77654410','Familiar directo','70144567',1,'2026-05-31 00:00:00.000000');
INSERT INTO "pacientes" VALUES(11,NULL,'Gabriela','Choque Ramos','8456721','1998-06-22','F','Soltera','Universitario','Enfermera','La Paz, Miraflores','73390018','Familiar directo','78100933',1,'2026-06-06 00:00:00.000000');
INSERT INTO "pacientes" VALUES(12,NULL,'Fernando','Aruquipa Limachi','4398210','1972-12-09','M','Casado','Secundaria','Chofer','El Alto, Río Seco','71876601','Familiar directo','71066781',1,'2026-06-12 00:00:00.000000');
INSERT INTO "pacientes" VALUES(13,NULL,'Valentina','Quispe Mamani','13254876','2016-03-15','F','Soltera','Primaria','Estudiante','El Alto, Villa Esperanza','70122334','Familiar directo','74332210',1,'2026-06-18 00:00:00.000000');
INSERT INTO "pacientes" VALUES(14,NULL,'Sebastián','Callisaya Ticona','13987102','2014-09-01','M','Soltero','Primaria','Estudiante','El Alto, Senkata','70122335','Familiar directo','75332210',1,'2026-06-24 00:00:00.000000');
INSERT INTO "pacientes" VALUES(15,NULL,'Patricia','Gutiérrez Flores','5123987','1987-01-27','F','Divorciada','Universitario','Abogada','La Paz, Sopocachi','72589014','Familiar directo','74109852',1,'2026-06-30 00:00:00.000000');
INSERT INTO "pacientes" VALUES(16,NULL,'Juan Carlos','Alanoca Mendoza','3876520','1966-05-30','M','Casado','Primaria','Albañil','El Alto, zona Rosas Pampa','67345589','Familiar directo','79855437',1,'2026-07-06 00:00:00.000000');
INSERT INTO "pacientes" VALUES(17,NULL,'Carmen','Nina Calle','4987123','1980-07-14','F','Casada','Secundaria','Ama de casa','El Alto, Villa Dolores','71203367','Familiar directo','77633021',1,'2026-07-12 00:00:00.000000');
INSERT INTO "pacientes" VALUES(18,NULL,'Luis Fernando','Poma Quisbert','7654398','1995-11-05','M','Soltero','Universitario','Ingeniero','El Alto, Ciudad Satélite','76091123','Familiar directo','73211906',1,'2026-07-18 00:00:00.000000');
INSERT INTO "pacientes" VALUES(19,NULL,'Daniela','Vargas Copa','8890231','2000-02-19','F','Soltera','Universitario','Estudiante','El Alto, Villa Esperanza','77812290','Familiar directo','70922187',1,'2026-07-24 00:00:00.000000');
INSERT INTO "pacientes" VALUES(20,NULL,'Ricardo','Mendoza Cruz','4210987','1970-04-08','M','Casado','Técnico','Carpintero','El Alto, zona Los Andes','71456678','Familiar directo','78766541',1,'2026-07-30 00:00:00.000000');
INSERT INTO "pacientes" VALUES(21,NULL,'Silvia','Torrez Huanca','6098345','1988-09-29','F','Casada','Universitario','Secretaria','La Paz, Villa Fátima','72234451','Familiar directo','71544322',1,'2026-08-05 00:00:00.000000');
INSERT INTO "pacientes" VALUES(22,NULL,'Mateo Andrés','Limachi Yujra','14321098','2018-06-12','M','Soltero','Inicial','—','El Alto, Villa Adela','70988112','Familiar directo','72118890',1,'2026-08-11 00:00:00.000000');
INSERT INTO "pacientes" VALUES(23,NULL,'Isabel','Apaza Chura','3567219','1962-01-21','F','Viuda','Primaria','Comerciante','El Alto, zona 12 de Octubre','67890012','Familiar directo','72100987',1,'2026-08-17 00:00:00.000000');
INSERT INTO "pacientes" VALUES(24,NULL,'Óscar','Quisbert Mamani','5789034','1984-03-03','M','Casado','Secundaria','Policía','El Alto, Río Seco','73345567','Familiar directo','77655433',1,'2026-08-23 00:00:00.000000');
INSERT INTO "pacientes" VALUES(25,NULL,'Camila','Rojas Chambi','9345761','2005-08-17','F','Soltera','Secundaria','Estudiante','El Alto, Senkata','77001234','Familiar directo','74321007',1,'2026-08-29 00:00:00.000000');
INSERT INTO "pacientes" VALUES(26,NULL,'Hugo','Chambi Tola','3012874','1958-10-02','M','Casado','Primaria','Jubilado','El Alto, Villa Esperanza','71190087','Familiar directo','77800911',1,'2026-09-04 00:00:00.000000');
INSERT INTO "pacientes" VALUES(27,NULL,'Paola','Yujra Callisaya','7120938','1993-12-24','F','Casada','Universitario','Contadora','El Alto, Ciudad Satélite','72678890','Familiar directo','70988762',1,'2026-09-10 00:00:00.000000');
INSERT INTO "pacientes" VALUES(28,NULL,'Miguel Ángel','Copa Nina','6543217','1989-05-16','M','Soltero','Técnico','Electricista','La Paz, Villa San Antonio','76543398','Familiar directo','78933456',1,'2026-09-16 00:00:00.000000');
INSERT INTO "pacientes" VALUES(29,NULL,'Lizeth','Laura Poma','8012376','1997-07-07','F','Soltera','Universitario','Psicóloga','El Alto, zona Ballivián','73987765','Familiar directo','75677893',1,'2026-09-22 00:00:00.000000');
INSERT INTO "pacientes" VALUES(30,NULL,'Ramiro','Tola Gutiérrez','4456102','1976-11-13','M','Casado','Secundaria','Panadero','El Alto, Villa Dolores','71672239','Familiar directo','79322761',1,'2026-09-28 00:00:00.000000');
INSERT INTO "pacientes" VALUES(31,NULL,'Sofía','Cruz Alanoca','13765409','2012-04-25','F','Soltera','Primaria','Estudiante','El Alto, Villa Esperanza','70345598','Familiar directo','78955430',1,'2026-10-04 00:00:00.000000');
INSERT INTO "pacientes" VALUES(32,NULL,'Wilson','Patzi Torrez','5302198','1981-02-10','M','Casado','Universitario','Docente','El Alto, zona 16 de Julio','72456612','Familiar directo','72166542',1,'2026-10-10 00:00:00.000000');
INSERT INTO "pacientes" VALUES(33,NULL,'Verónica','Chura Aruquipa','6678120','1991-09-08','F','Casada','Técnico','Cosmetóloga','El Alto, Villa Adela','76219980','Familiar directo','70899126',1,'2026-10-16 00:00:00.000000');
INSERT INTO "pacientes" VALUES(34,NULL,'Alejandro','Ramos Quispe','8567342','1999-01-03','M','Soltero','Universitario','Estudiante','La Paz, Obrajes','77345521','Familiar directo','71255437',1,'2026-10-22 00:00:00.000000');
INSERT INTO "pacientes" VALUES(35,NULL,'Norma','Calle Condori','3789012','1968-06-19','F','Casada','Primaria','Artesana','El Alto, Senkata','67123390','Familiar directo','70933217',1,'2026-10-28 00:00:00.000000');
INSERT INTO "pacientes" VALUES(36,NULL,'Kevin','Mamani Huanca','9876123','2007-12-01','M','Soltero','Secundaria','Estudiante','El Alto, Río Seco','77890034','Familiar directo','74300987',1,'2026-11-03 00:00:00.000000');
CREATE TABLE tratamientos (
	id INTEGER NOT NULL, 
	paciente_id INTEGER NOT NULL, 
	area VARCHAR(60), 
	pieza VARCHAR(20), 
	descripcion VARCHAR(200) NOT NULL, 
	estado VARCHAR(20), 
	sesiones INTEGER, 
	costo FLOAT, 
	creado DATETIME, 
	PRIMARY KEY (id), 
	FOREIGN KEY(paciente_id) REFERENCES pacientes (id)
);
INSERT INTO "tratamientos" VALUES(1,1,'Periodoncia','—','Profilaxis y destartraje','en_curso',2,150.0,'2026-11-29 15:00:27.542811');
INSERT INTO "tratamientos" VALUES(2,1,'Operatoria','16','Restauración con resina (O-M)','planificado',1,200.0,'2026-11-29 15:00:27.542813');
INSERT INTO "tratamientos" VALUES(3,1,'Endodoncia','36','Tratamiento de conducto','completado',3,600.0,'2026-11-29 15:00:27.542813');
INSERT INTO "tratamientos" VALUES(4,6,'Periodoncia','—','Raspado y alisado radicular','planificado',2,250.0,'2026-11-29 15:00:27.542813');
INSERT INTO "tratamientos" VALUES(5,7,'Periodoncia','—','Profilaxis y destartraje','completado',2,150.0,'2026-11-29 20:17:53.687772');
INSERT INTO "tratamientos" VALUES(6,8,'Operatoria','26','Restauración con resina','en_curso',1,180.0,'2026-11-29 20:17:53.687775');
INSERT INTO "tratamientos" VALUES(7,9,'Endodoncia','46','Tratamiento de conducto','planificado',3,600.0,'2026-11-29 20:17:53.687776');
INSERT INTO "tratamientos" VALUES(8,10,'Cirugía','38','Exodoncia de tercer molar','completado',1,350.0,'2026-11-29 20:17:53.687776');
INSERT INTO "tratamientos" VALUES(9,11,'Periodoncia','—','Profilaxis y destartraje','en_curso',2,150.0,'2026-11-29 20:17:53.687777');
INSERT INTO "tratamientos" VALUES(10,12,'Prótesis Fija','21','Corona metal-cerámica','planificado',3,900.0,'2026-11-29 20:17:53.687777');
INSERT INTO "tratamientos" VALUES(11,13,'Odontopediatría','—','Aplicación de flúor y sellantes','completado',1,120.0,'2026-11-29 20:17:53.687777');
INSERT INTO "tratamientos" VALUES(12,14,'Odontopediatría','—','Aplicación de flúor y sellantes','en_curso',1,120.0,'2026-11-29 20:17:53.687778');
INSERT INTO "tratamientos" VALUES(13,15,'Operatoria','36','Sellante de fosas y fisuras','planificado',1,80.0,'2026-11-29 20:17:53.687778');
INSERT INTO "tratamientos" VALUES(14,16,'Periodoncia','—','Raspado y alisado radicular','completado',2,250.0,'2026-11-29 20:17:53.687778');
INSERT INTO "tratamientos" VALUES(15,17,'Periodoncia','—','Profilaxis y destartraje','en_curso',2,150.0,'2026-11-29 20:17:53.687779');
INSERT INTO "tratamientos" VALUES(16,18,'Operatoria','26','Restauración con resina','planificado',1,180.0,'2026-11-29 20:17:53.687779');
INSERT INTO "tratamientos" VALUES(17,19,'Endodoncia','46','Tratamiento de conducto','completado',3,600.0,'2026-11-29 20:17:53.687779');
INSERT INTO "tratamientos" VALUES(18,20,'Cirugía','38','Exodoncia de tercer molar','en_curso',1,350.0,'2026-11-29 20:17:53.687779');
INSERT INTO "tratamientos" VALUES(19,21,'Periodoncia','—','Profilaxis y destartraje','planificado',2,150.0,'2026-11-29 20:17:53.687780');
INSERT INTO "tratamientos" VALUES(20,22,'Odontopediatría','—','Aplicación de flúor y sellantes','completado',1,120.0,'2026-11-29 20:17:53.687780');
INSERT INTO "tratamientos" VALUES(21,23,'Prótesis Removible','—','Prótesis parcial removible','en_curso',4,1200.0,'2026-11-29 20:17:53.687780');
INSERT INTO "tratamientos" VALUES(22,24,'Ortodoncia','—','Ortodoncia con brackets metálicos','planificado',24,5500.0,'2026-11-29 20:17:53.687781');
INSERT INTO "tratamientos" VALUES(23,25,'Operatoria','36','Sellante de fosas y fisuras','completado',1,80.0,'2026-11-29 20:17:53.687781');
INSERT INTO "tratamientos" VALUES(24,26,'Periodoncia','—','Raspado y alisado radicular','en_curso',2,250.0,'2026-11-29 20:17:53.687781');
INSERT INTO "tratamientos" VALUES(25,27,'Periodoncia','—','Profilaxis y destartraje','planificado',2,150.0,'2026-11-29 20:17:53.687782');
INSERT INTO "tratamientos" VALUES(26,28,'Operatoria','26','Restauración con resina','completado',1,180.0,'2026-11-29 20:17:53.687782');
INSERT INTO "tratamientos" VALUES(27,29,'Endodoncia','46','Tratamiento de conducto','en_curso',3,600.0,'2026-11-29 20:17:53.687782');
INSERT INTO "tratamientos" VALUES(28,30,'Cirugía','38','Exodoncia de tercer molar','planificado',1,350.0,'2026-11-29 20:17:53.687782');
INSERT INTO "tratamientos" VALUES(29,31,'Periodoncia','—','Profilaxis y destartraje','completado',2,150.0,'2026-11-29 20:17:53.687783');
INSERT INTO "tratamientos" VALUES(30,32,'Prótesis Fija','21','Corona metal-cerámica','en_curso',3,900.0,'2026-11-29 20:17:53.687783');
INSERT INTO "tratamientos" VALUES(31,33,'Prótesis Removible','—','Prótesis parcial removible','planificado',4,1200.0,'2026-11-29 20:17:53.687783');
INSERT INTO "tratamientos" VALUES(32,34,'Ortodoncia','—','Ortodoncia con brackets metálicos','completado',24,5500.0,'2026-11-29 20:17:53.687783');
INSERT INTO "tratamientos" VALUES(33,35,'Operatoria','36','Sellante de fosas y fisuras','en_curso',1,80.0,'2026-11-29 20:17:53.687784');
INSERT INTO "tratamientos" VALUES(34,36,'Periodoncia','—','Raspado y alisado radicular','planificado',2,250.0,'2026-11-29 20:17:53.687784');
CREATE TABLE usuarios (
	id INTEGER NOT NULL, 
	email VARCHAR(120) NOT NULL, 
	password_hash VARCHAR(256) NOT NULL, 
	rol VARCHAR(20) NOT NULL, 
	nombre VARCHAR(120) NOT NULL, 
	telefono VARCHAR(30), 
	especialidad VARCHAR(120), 
	activo BOOLEAN, 
	creado DATETIME, 
	ultimo_acceso DATETIME, 
	PRIMARY KEY (id)
);
INSERT INTO "usuarios" VALUES(1,'admin@clinica.com','scrypt:32768:8:1$CnhZ5UeQTiNsODPr$e8cb5d573b5f8e3c9bd330c09381ab824b5cafa0574cc086108cdaa06952bc5c3d94f876169e534f198eee4f3cf393edc9e1de3e3ddb47c2a8f5e541b19507dc','admin','Valeria Rocha','70000001',NULL,1,'2026-11-29 15:00:27.531424','2026-11-29 20:17:59.239301');
INSERT INTO "usuarios" VALUES(2,'doctor@clinica.com','scrypt:32768:8:1$rtVzklDCdXbeBigf$47818ed64c34c80549d24a6475abdb288971f235c9d283a110df88395392bed8c52e3a4218dc812dcd565f800694064218c5fbaecde21f0bf6aaacdf47ed008b','doctor','Dr. Andrés Mamani','70000002','Odontología general',1,'2026-11-29 15:00:27.531430','2026-11-29 20:17:53.892497');
INSERT INTO "usuarios" VALUES(3,'paciente@clinica.com','scrypt:32768:8:1$4ClFmNbw85XWvluX$61d58d8b439b8ba64ac6c25bb5eca8f33bda06f20276f2098814eb9c7892a268d192a3f15f265d5e54dc028caa9619daab27b519daaa0788f97472a87e4700b2','paciente','Ana Flores','71234210',NULL,1,'2026-11-29 15:00:27.531430',NULL);
CREATE UNIQUE INDEX ix_usuarios_email ON usuarios (email);
COMMIT;
