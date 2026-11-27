LEGAL_PROVISIONS = {
    #Workplace rights
    "Workplace sexual harassment": [2, 3],
    "Maternity benefits": [60, 62, 68],
    "Workplace harassment complaint procedure": [9, 10, 11, 12, 13],
    "Retaliation after reporting harassment": [3, 12, 19],
    "Equal remuneration and discrimination": [3],
    "Dismissal connected with pregnancy": [68],
    "Workplace sexual harassment outside office": [2, 3],

    #Domestic violence
    "Domestic violence protection": [3, 12, 17, 18, 19, 20, 21, 22, 23],
    "Economic abuse": [3, 20],
    "Physical violence in domestic relationship": [3, 18, 20],
    "Threats and emotional abuse at home": [3, 18],
    "Threatened eviction from shared household":[17, 19],
    "Sexual abuse in domestic relationship": [3, 18],
    "Interim protection and urgent relief": [23],

    #Marraige and family
    "Maintenance": [144],
    "Child custody and welfare": [7, 12, 17, 25],
    "Divorce and judicial separation": [10, 13],
    "Maintenance for children": [144],
    "Domestic violence and maintenance together": [20, 26],
    "Child marriage concerns": [3, 12, 13, 15],
    "Dowry demands and harassment": [3, 4],

    #Financial and property rights
    "Daughter's inheritance in Hindu coparcenary": [6],
    "Stridhan and property control": [3, 19],
    "Widow inheritance and succession": [8, 10],
    "Women ownership of self-acquired property": [14],
    "Property partition dispute": [6],
    "Financial coercion and control": [3, 20],
    "Recovery of stridhan": [19],

    #Safety and protection
    "Stalking": [78],
    "Sexual harassment": [75],
    "Cyberstalking and repeated online contact": [78],
    "Online impersonation and fake profiles": ["66C", "66D"],
    "Non-consensual sharing of intimate images": ["66E", 67, "67A"],
    "Sexual assault and immediate support": list(range(63, 80)),
    "Threats of violence": [351]
}

def get_relevant_sections(title):
    return LEGAL_PROVISIONS.get(title, [])