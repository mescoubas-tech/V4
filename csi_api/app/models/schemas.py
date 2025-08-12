from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class Finding(BaseModel):
    id: str
    rule_id: str
    title: str
    severity: str
    article: Optional[str] = None
    description: str
    confidence: float = 0.7
    spans: Optional[List[Dict[str, Any]]] = None

class AnalysisResult(BaseModel):
    document_name: str
    findings: List[Finding]
    summary: str
    stats: Dict[str, Any]

class FeedbackItem(BaseModel):
    rule_id: str
    correct: bool
    comment: Optional[str] = None

class TrainPayload(BaseModel):
    document_name: str
    findings: List[Finding]
    feedback: List[FeedbackItem]

class RuleItem(BaseModel):
    id: str
    title: str
    description: str
    pattern: str
    article: str
    severity: str = "medium"
    weight: float = 1.0
    category: str = "Général"
