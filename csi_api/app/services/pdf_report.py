from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib.utils import simpleSplit
from ..models.schemas import AnalysisResult

def build_pdf_report(result: AnalysisResult, out_path: str):
    c = canvas.Canvas(out_path, pagesize=A4)
    width, height = A4
    y = height - 2*cm

    def draw_wrapped(text, x, y, max_width):
        lines = simpleSplit(text, 'Helvetica', 10, max_width)
        for line in lines:
            c.drawString(x, y, line)
            y -= 12
        return y

    c.setFont("Helvetica-Bold", 14)
    c.drawString(2*cm, y, "Rapport d'analyse CSI")
    y -= 20
    c.setFont("Helvetica", 10)
    y = draw_wrapped(f"Document: {result.document_name}", 2*cm, y, width-4*cm)
    y = draw_wrapped(f"Résumé: {result.summary}", 2*cm, y, width-4*cm)
    y = draw_wrapped(f"Statistiques: {result.stats}", 2*cm, y, width-4*cm)

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2*cm, y, "Manquements détectés")
    y -= 16
    c.setFont("Helvetica", 10)

    if not result.findings:
        y = draw_wrapped("Aucun manquement détecté.", 2*cm, y, width-4*cm)
    else:
        for f in result.findings:
            y = draw_wrapped(f"- [{f.severity.upper()}] {f.title} (règle {f.rule_id}, article {f.article}, confiance {f.confidence})", 2*cm, y, width-4*cm)
            for sp in (f.spans or [])[:2]:
                snippet = sp.get('snippet', '').replace('\n', ' ')
                y = draw_wrapped(f"  > ...{snippet}...", 2.5*cm, y, width-5*cm)
            y -= 6
            from reportlab.lib.pagesizes import A4
            width, height = A4
            if y < 3*cm:
                c.showPage()
                c.setFont("Helvetica", 10)
                y = height - 2*cm

    c.showPage()
    c.save()
