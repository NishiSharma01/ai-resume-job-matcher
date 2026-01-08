import json
from typing import List,Dict

def load_skill_taxonomy(path: str) -> Dict[str, List[str]]:
    """
    Load skill taxonomy from JSON file.
    """
    with open(path, "r") as f:
        return json.load(f)

#core skill matching logic
def extract_skills(cleaned_text: str, skill_taxonomy: Dict[str, List[str]]) -> Dict[str, List[str]]:
    """
    Extract skills from cleaned text using word-level matching.
    """
    extracted_skills = {}
    text_tokens = cleaned_text.split()

    for category, skills in skill_taxonomy.items():
        matched = []

        for skill in skills:
            skill_tokens = skill.split()
            if all(token in text_tokens for token in skill_tokens):
                matched.append(skill)

        if matched:
            extracted_skills[category] = matched

    return extracted_skills

print("USING UPDATED SKILL EXTRACTOR")

    
if __name__ == "__main__":
    from src.preprocessing.text_cleaner import clean_text

    sample = "I have experience in Python, Machine Learning, NLP and Docker."
    cleaned = clean_text(sample)

    print("CLEANED TEXT:")
    print(cleaned)
    print("-" * 50)

    taxonomy = load_skill_taxonomy("data/skills_taxonomy.json")
    skills = extract_skills(cleaned, taxonomy)

    print("EXTRACTED SKILLS:")
    print(skills)

