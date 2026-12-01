
import csv
import io
from collections import Counter
from datetime import date

from flask import Response

from app.models import ESTADOS_CITA, ESTADOS_TRATAMIENTO

ETIQUETAS_CARAS = {"caries": "Caries", "obturado": "Obturado", "sellante": "Sellante", "defectuosa": "Rest. defectuosa"}
ETIQUETAS_PIEZA = {"ausente": "Ausente", "extraccion": "Extracción indicada", "corona": "Corona",
                   "endodoncia": "Endodoncia", "implante": "Implante", "protesis": "Prótesis", "erupcion": "En erupción"}


def resumen(p):
    citas = p.citas
    est = Counter(c.estado for c in citas)
    atendidas, canceladas = est.get("atendida", 0), est.get("cancelada", 0)
    trat = p.tratamientos
    costo_total = sum(t.costo or 0 for t in trat if t.estado != "suspendido")
    costo_hecho = sum(t.costo or 0 for t in trat if t.estado == "completado")
    odo = (p.odontograma.datos if p.odontograma else {}) or {}
    caras = Counter(v for d in odo.values() for v in (d.get("caras") or {}).values())
    piezas = Counter(d.get("estado") for d in odo.values() if d.get("estado"))
    hoy = date.today()
    proxima = next((c for c in sorted(citas, key=lambda c: (c.fecha, c.hora))
                    if c.fecha >= hoy and c.estado in ("confirmada", "pendiente", "espera")), None)
    return {
        "citas_total": len(citas), "por_estado": est, "atendidas": atendidas, "canceladas": canceladas,
        "asistencia": round(100 * atendidas / (atendidas + canceladas)) if (atendidas + canceladas) else None,
        "trat_total": len(trat), "trat_estado": Counter(t.estado for t in trat),
        "trat_completados": sum(1 for t in trat if t.estado == "completado"),
        "costo_total": costo_total, "costo_hecho": costo_hecho, "costo_pendiente": costo_total - costo_hecho,
        "avance": round(100 * costo_hecho / costo_total) if costo_total else 0,
        "caras": [(ETIQUETAS_CARAS.get(k, k), n) for k, n in caras.most_common()],
        "piezas": [(ETIQUETAS_PIEZA.get(k, k), n) for k, n in piezas.most_common()],
        "piezas_registradas": len(odo),
        "ultima_historia": p.historias[0] if p.historias else None,
        "ultima_ficha": p.fichas[0] if p.fichas else None,
        "proxima": proxima, "ultima_atencion": p.ultima_atencion,
        "generado": date.today(),
    }


def csv_paciente(p, clinico=True):
    out = io.StringIO()
    w = csv.writer(out, delimiter=";")
    w.writerow(["REPORTE DEL PACIENTE", p.nombre_completo])
    w.writerow(["CI", p.ci or "", "Edad", p.edad if p.edad is not None else "", "Teléfono", p.telefono or ""])
    w.writerow([])
    w.writerow(["CITAS"])
    w.writerow(["Fecha", "Hora", "Área", "Motivo", "Estado"])
    for c in p.citas:
        w.writerow([c.fecha.isoformat(), c.hora, c.area or "", c.motivo or "", ESTADOS_CITA[c.estado][0]])
    w.writerow([])
    w.writerow(["TRATAMIENTOS"])
    w.writerow(["Área", "Pieza", "Tratamiento", "Sesiones", "Costo (Bs)", "Estado"])
    for t in p.tratamientos:
        w.writerow([t.area or "", t.pieza or "", t.descripcion, t.sesiones, f"{t.costo or 0:.2f}", ESTADOS_TRATAMIENTO[t.estado][0]])
    if clinico:
        w.writerow([])
        w.writerow(["EVOLUCIONES"])
        w.writerow(["Fecha", "Pieza", "Procedimiento", "Descripción", "Indicaciones"])
        for e in p.evoluciones:
            w.writerow([e.fecha.isoformat(), e.pieza or "", e.procedimiento, e.descripcion or "", e.indicaciones or ""])
    nombre = f"reporte_{p.apellidos}_{p.nombres}_{date.today().isoformat()}.csv".replace(" ", "_")
    return Response("﻿" + out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename={nombre}"})
