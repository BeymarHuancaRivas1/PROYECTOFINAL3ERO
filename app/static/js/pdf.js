
function descargarPDF(selector, nombre, boton) {
  const el = document.querySelector(selector);
  if (!el || typeof html2pdf === 'undefined') { window.print(); return; }
  const txt = boton ? boton.innerHTML : null;
  if (boton) { boton.disabled = true; boton.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Generando…'; }
  document.body.classList.add('pdf-mode');
  window.scrollTo(0, 0);

  const pie = (document.querySelector('.doc-inst .l2') || {}).textContent || '';
  const fin = () => {
    document.body.classList.remove('pdf-mode');
    if (boton) { boton.disabled = false; boton.innerHTML = txt; }
  };

  return html2pdf().set({
    margin: [14, 13, 16, 13],               // mm: sup, der, inf, izq
    filename: nombre || 'documento.pdf',
    image: { type: 'jpeg', quality: 0.98 },
    html2canvas: { scale: 2, useCORS: true, backgroundColor: '#ffffff', scrollX: 0, scrollY: 0 },
    jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' },
    pagebreak: { mode: ['css', 'legacy'], avoid: ['.avoid-break', 'tr', '.dv-row', '.tile', '.odo', '.legend', '.stat', '.doc-sign', '.doc-annex', '.hbar'] }
  }).from(el).toPdf().get('pdf').then(pdf => {
    const n = pdf.internal.getNumberOfPages();
    const w = pdf.internal.pageSize.getWidth(), h = pdf.internal.pageSize.getHeight();
    for (let i = 1; i <= n; i++) {
      pdf.setPage(i);
      pdf.setDrawColor(190); pdf.setLineWidth(0.2);
      pdf.line(13, h - 11, w - 13, h - 11);
      pdf.setFont('helvetica', 'normal'); pdf.setFontSize(7.5); pdf.setTextColor(110);
      pdf.text(pie.trim() + ' · Documento confidencial', 13, h - 7);
      pdf.text('Página ' + i + ' de ' + n, w - 13, h - 7, { align: 'right' });
    }
  }).save().then(fin, fin);
}
