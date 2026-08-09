"""RxExplain - Medical Prescription Explanation System.

Turns Indian-style prescription text into plain-English patient explanations
at a grade 6-8 reading level, and benchmarks three systems against each other:

    A. rule    - deterministic abbreviation expander (no LLM)
    B. zeroshot- naive single-prompt LLM baseline
    C. sota    - structured extraction -> drug-label retrieval -> grounded
                 few-shot generation -> safety layer -> self-verification
"""

__version__ = "1.0.0"

SYSTEMS = ("rule", "zeroshot", "sota")
