
from app.services.analyzer import Analyzer
from app.services.learning import LearningDB

rules = [
    {"id":"R001","title":"Test","description":"desc","pattern":"violation","article":"L000","severity":"high","weight":1.0,"category":"Autorisations"}
]

def test_analyze_text(tmp_path):
    learning = LearningDB(path=str(tmp_path / "ldb.json"))
    analyzer = Analyzer(rules, learning)
    res = analyzer.analyze_text("There is a violation here.", "foo.txt")
    assert res.stats["rules_triggered"] == 1
    assert res.findings[0].rule_id == "R001"
