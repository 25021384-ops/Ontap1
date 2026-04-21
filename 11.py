def check_tall_male(gender: str, height: float) -> bool:
    male_keywords = ['male', 'm', 'nam']
    normalized_gender = gender.strip().lower()
    return (normalized_gender in male_keywords) and (height > 1.70)