# explore garden-path sentences with spaCy
import spacy

nlp = spacy.load("en_core_web_sm")  # small model is enough here

# garden-path sentences list
gardenpathSentences = [
    # the two sentances I found
    "The old man the boats.",
    "The complex houses married and single soldiers and their families.",
    # plus the given three:
    "Mary gave the child a Band-Aid.",
    "That Jill is never here hurts.",
    "The cotton clothing is made of grows in Mississippi."
]

# tokenise & run NER
for sent in gardenpathSentences:
    doc = nlp(sent)
    print("\nSentence:", sent)
    print("Tokens:   ", [tok.text for tok in doc])
    print("Entities: ", [(ent.text, ent.label_) for ent in doc.ents])
    # explain any labels you don’t recognise
    for ent in doc.ents:
        print("  ", ent.label_, "-", spacy.explain(ent.label_))

"""
Comments

1. PERSON → 'People, including fictional'
   • spaCy tagged 'Mary' and 'Jill' as PERSON, which is correcr since they are names.

2. GPE → 'Countries, cities, states'
   • spaCy tagged 'Mississippi' as GPE, which makes sense because it's a state.
"""

