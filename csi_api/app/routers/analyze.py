import os, yaml
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from typing import Optional
from ..core.config import get_settings
from ..models.schemas import AnalysisResult, TrainPayload
from ..services.analyzer import Analyzer
from ..services.learning import LearningDB

router = APIRouter(prefix="/analyze", tags=["analyze"])

def _load_rules():
    with open(get_settings().RULES_PATH, "r", encoding="utf-8") as f:
        import yaml
        return yaml.safe_load(f).get("rules", [])

def _rules_by_id():
    rb = {}
    for r in _load_rules():
        rb[r['id']] = r
    return rb

def _get_analyzer() -> Analyzer:
    rules = _load_rules()
    learning = LearningDB()
    return Analyzer(rules, learning)

@router.post("/", response_model=AnalysisResult)
async def analyze_file(file: UploadFile = File(...), export_pdf: Optional[bool] = Form(False)):
    try:
        tmp_path = os.path.join(get_settings().MODEL_DIR, f"upload_{file.filename}")
        os.makedirs(os.path.dirname(tmp_path), exist_ok=True)
        with open(tmp_path, "wb") as f_out:
            f_out.write(await file.read())
        analyzer = _get_analyzer()
        result = analyzer.analyze_file(tmp_path)

        if export_pdf:
            pdf_path = os.path.join(get_settings().MODEL_DIR, f\"report_{os.path.splitext(os.path.basename(tmp_path))[0]}.pdf\")
            analyzer.export_pdf(result, pdf_path)
            result_dict = result.model_dump()
            result_dict[\"report_pdf_path\"] = pdf_path
            return result_dict

        return result
    except Exception as e:
        raise HTTPException(400, f\"Erreur d'analyse: {e}\")

@router.post("/train")
async def train(payload: TrainPayload):
    learning = LearningDB()
    learning.update_with_feedback([fb.model_dump() for fb in payload.feedback])
    rb = _rules_by_id()
    for fb in payload.feedback:
        r = rb.get(fb.rule_id)
        if r:
            learning.update_category_weight(r.get('category', 'Général'), fb.correct)
    return {\"status\": \"updated\", \"count\": len(payload.feedback)}

@router.get("/report")
def download_report(path: str):
    if not os.path.exists(path):
        raise HTTPException(404, \"Fichier non trouvé\")
    return FileResponse(path, filename=os.path.basename(path), media_type=\"application/pdf\")
