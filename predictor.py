def predict_pass(study_hours: float) -> str:
    """Predict whether a student passes based on study hours."""
    if study_hours >= 5:
        return "Pass"
    return "Needs Improvement"
