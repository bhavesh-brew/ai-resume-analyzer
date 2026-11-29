import spacy

# Load the English NLP model only once
nlp = spacy.load("en_core_web_sm")


def extract_entities(text):
    """
    Extract named entities from resume text using spaCy.
    """

    doc = nlp(text)

    data = {
        "person": "",
        "organizations": [],
        "locations": [],
        "dates": []
    }

    for ent in doc.ents:

        if ent.label_ == "PERSON" and not data["person"]:
            data["person"] = ent.text

        elif ent.label_ == "ORG":
            if ent.text not in data["organizations"]:
                data["organizations"].append(ent.text)

        elif ent.label_ == "GPE":
            if ent.text not in data["locations"]:
                data["locations"].append(ent.text)

        elif ent.label_ == "DATE":
            if ent.text not in data["dates"]:
                data["dates"].append(ent.text)

    return data