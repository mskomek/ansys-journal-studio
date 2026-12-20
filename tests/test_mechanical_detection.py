"""Recognize documented Mechanical calls in standalone Python documents."""

from ansys_journal_studio.core.ansys_lint.detection import detect


def test_mechanical_model_calls_are_detected_conservatively():
    for text in ("Model.AddStaticStructuralAnalysis()\n", "Model.Mesh.GenerateMesh()\n",
                 "result = Model.Analyses[0].Solution.AddEquivalentStress()\n"):
        assert detect("journal.py", text).dialect == "mechanical-python"
    assert detect("journal.py", "Model.unrelated()\n").dialect != "mechanical-python"
