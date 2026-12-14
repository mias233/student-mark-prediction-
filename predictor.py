def predict_pass(study_hours: float) -> str:
    """Predict student outcome based on study hours."""
    if study_hours >= 5:
        return "Pass"
    if study_hours > 1:
        return "Needs Improvement"
    return "Probability of Failing"
