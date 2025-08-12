import re
import uuid
import logging
from typing import List, Dict, Any
from ..models.schemas import Finding, AnalysisResult
from .document_loader import load_text_from_any
from .learning import LearningDB
from .pdf_report import build_pdf_report

logger = logging.getLogger(__name__)

class Analyzer:
    def __init__(self, rules: List[Dict[str, Any]], learning: LearningDB):
        self.rules = rules
        self.learning = learning

    @staticmethod
    def _compile(pattern: str):
        return re.compile(pattern, flags=re.IGNORECASE | re.MULTILINE | re.DOTALL)

    def analyze_text(self, text: str, doc_name: str) -> AnalysisResult:
        findings = []
        total_hits = 0
        for rule in self.rules:
            pattern = self._compile(rule["pattern"])
            matches = list(pattern.finditer(text))
            if not matches:
                continue

            r_weight = self.learning.get_rule_weight(rule["id"], default=rule.get("weight", 1.0))
            c_weight = self.learning.get_category_weight(rule.get("category", "Général"), default=1.0)
            eff_weight = (r_weight * 0.7) + (c_weight * 0.3)
            conf = min(0.97, 0.58 + 0.1 * len(matches) + 0.12 * eff_weight)

            spans = [{"start": m.start(), "end": m.end(), "snippet": text[max(0, m.start()-80):m.end()+80]} for m in matches]
            f = Finding(
                id=str(uuid.uuid4()),
                rule_id=rule["id"],
                title=rule["title"],
                severity=rule.get("severity","medium"),
                article=rule.get("article"),
                description=rule["description"],
                confidence=round(conf,2),
                spans=spans
            )
            total_hits += len(matches)
            findings.append(f)

        summary = self._make_summary(findings)
        stats = {"rules_triggered": len(findings), "total_hits": total_hits}
        return AnalysisResult(document_name=doc_name, findings=findings, summary=summary, stats=stats)

    def analyze_file(self, file_path: str) -> AnalysisResult:
        text = load_text_from_any(file_path)
        return self.analyze_text(text, doc_name=os.path.basename(file_path))

    def _make_summary(self, findings: List[Finding]) -> str:
        if not findings:
            return "Aucun manquement détecté selon les règles actuelles."
        top = sorted(findings, key=lambda f: (f.severity != "high", -f.confidence))
        tops = ", ".join(f"{f.rule_id} ({f.title})" for f in top[:3])
        return f"Principaux manquements: {tops}."

    def export_pdf(self, result: AnalysisResult, out_path: str) -> str:
        build_pdf_report(result, out_path)
        return out_path
