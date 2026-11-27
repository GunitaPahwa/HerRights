"""Contextual retrieval rules for HerRights.
Each tuple is an alternative rule; every group in a tuple must match.
Expressions within a group are alternatives. These are retrieval hints,
not determinations that a legal violation has occurred.
"""

WORK = ['work', 'workplace', 'office', 'manager', 'boss', 'employer', 'company', 'colleague', 'coworker', 'supervisor']
HOME = ['husband', 'wife', 'partner', 'spouse', 'in laws', 'domestic relationship', 'live in partner']
MONEY = ['money', 'salary', 'earnings', 'income', 'bank account', 'finances', 'wages']
CONTROL = ['controls', 'takes', 'withholds', 'refuses', 'does not allow', 'doesn t allow', 'won t let', 'not allowed', 'denies', 'prevents', 'keeps']
DENIAL = ['refuses', 'denied', 'denies', 'withholds', 'not giving', 'won t give', 'does not give', 'doesn t give', 'not paying', 'excluded', 'refusing']
SEXUAL = ['sexual comments', 'sexual remarks', 'sexual jokes', 'sexual messages', 'sexual advances', 'unwanted touching', 'inappropriate touching', 'sexual harassment', 'sexually explicit remarks']
PREGNANCY = ['pregnant', 'pregnancy', 'maternity', 'maternity leave']
DISMISSAL = ['fired', 'fire me', 'dismissed', 'terminated', 'lost my job', 'lose my job', 'termination', 'dismissal', 'sacked']
REPORT = ['complain', 'complained', 'complaint', 'report', 'reported', 'reporting']
HARASSMENT = ['harassment', 'harassing', 'harassed'] + SEXUAL
PHYSICAL = ['hits me', 'beats me', 'slaps me', 'punches me', 'kicks me', 'physically hurts me', 'physical violence', 'physical abuse', 'assaulted me']
THREAT = ['threatens', 'threatened', 'threatening', 'threats', 'intimidates', 'intimidation']
CHILD = ['child', 'children', 'son', 'daughter', 'kids']
PROPERTY = ['property', 'land', 'house', 'estate', 'inheritance']
JEWELLERY = ['jewellery', 'jewelry', 'gold', 'stridhan', 'wedding gifts']
ONLINE = ['online', 'social media', 'instagram', 'facebook', 'whatsapp', 'internet', 'messages', 'account']

CONTEXT_RULES = {
    # Workplace Rights
    'workplace sexual harassment': [(WORK, SEXUAL)],
    'maternity benefits': [(WORK, PREGNANCY, DENIAL + ['leave', 'benefits', 'pay'])],
    'workplace harassment complaint procedure': [(WORK, HARASSMENT, ['how to complain', 'where to complain', 'how to report', 'where to report', 'internal committee', 'file a complaint'])],
    'retaliation after reporting harassment': [(WORK, HARASSMENT, REPORT, DISMISSAL + ['demoted', 'demotion', 'punished', 'retaliation', 'salary cut', 'transferred'])],
    'equal remuneration and discrimination': [(WORK, ['salary', 'pay', 'wages', 'promotion'], ['less than men', 'male colleagues', 'male coworkers', 'because i am a woman', 'gender discrimination', 'unequal pay', 'paid less'])],
    'dismissal connected with pregnancy': [(WORK, PREGNANCY, DISMISSAL)],
    'workplace sexual harassment outside office': [(WORK, SEXUAL, ['work trip', 'business trip', 'office party', 'client meeting', 'work travel', 'offsite', 'outside office'])],
    
    # Domestic Violence
    'domestic violence protection': [(HOME, PHYSICAL + ['domestic abuse', 'domestic violence'])],
    'economic abuse': [(HOME, MONEY, CONTROL)],
    'physical violence in domestic relationship': [(HOME, PHYSICAL)],
    'threats and emotional abuse at home': [(HOME, ['verbal abuse', 'emotional abuse', 'insults me', 'humiliates me', 'threatens me', 'threatened to kill', 'threatens to hurt', 'intimidates me'])],
    'threatened eviction from shared household': [(HOME, ['home', 'house', 'shared household'], ['throw me out', 'kick me out', 'evict me', 'locked me out', 'force me to leave'])],
    'sexual abuse in domestic relationship': [(HOME, ['forced sex', 'forces me to have sex', 'forced me to have sex', 'sexual abuse', 'sexual violence', 'coerced intimacy', 'sex without my consent'])],
    'interim protection and urgent relief': [(HOME, PHYSICAL + THREAT, ['immediate danger', 'urgent protection', 'need protection now', 'unsafe right now', 'emergency'])],
    
    # Marriage & Family
    'maintenance': [(HOME, ['financial support', 'living expenses', 'maintenance', 'household expenses'], DENIAL + ['abandoned me', 'left me'])],
    'child custody and welfare': [(CHILD, ['custody', 'visitation', 'keeps my child', 'won t let me see', 'refuses to let me see', 'take my child away'])],
    'divorce and judicial separation': [(HOME + ['marriage'], ['want a divorce', 'want divorce', 'file for divorce', 'end my marriage', 'end the marriage', 'judicial separation', 'legal separation'])],
    'maintenance for children': [(CHILD, ['school fees', 'expenses', 'financial support', 'child support', 'maintenance'], DENIAL + ['refuses to pay', 'won t pay'])],
    'domestic violence and maintenance together': [(HOME, PHYSICAL + ['domestic abuse', 'domestic violence'], ['maintenance', 'financial support', 'living expenses', 'household expenses'], DENIAL)],
    'child marriage concerns': [(['marriage', 'marry', 'wedding', 'getting married'], ['underage', 'minor', 'under 18', 'before 18', '15 years old', '16 years old', '17 years old', 'i am 15', 'i am 16', 'i am 17'])],
    'dowry demands and harassment': [(HOME, ['dowry', 'money from my parents', 'gifts from my parents', 'expensive gifts', 'money from my family'], ['demand', 'demands', 'demanding', 'asking', 'asks', 'pressure', 'harass', 'harassment', 'threatens'])],
    
    # Financial & Property Rights
    "daughter s inheritance in hindu coparcenary": [(['father', 'brother', 'brothers', 'daughter', 'ancestral'], PROPERTY, ['share', 'inherit', 'inheritance', 'partition', 'excluded'])],
    'stridhan and property control': [(HOME, JEWELLERY, CONTROL + ['took', 'taken', 'kept'])],
    'widow inheritance and succession': [(['widow', 'husband died', 'husband passed away', 'late husband'], PROPERTY, ['share', 'inheritance', 'inherit', 'succession'] + DENIAL)],
    'women ownership of self acquired property': [(['my property', 'my house', 'my land', 'property in my name', 'self acquired property', 'bought myself'], ['cannot sell', 'not allowed to sell', 'won t let me sell', 'took', 'taken', 'controls', 'transfer', 'ownership'])],
    'property partition dispute': [(PROPERTY, ['family', 'brother', 'brothers', 'siblings', 'ancestral', 'co owner'], ['partition', 'divide', 'division', 'share'], DENIAL + ['dispute', 'disagreement'])],
    'financial coercion and control': [(MONEY, CONTROL, ['against my will', 'forced', 'coerced', 'not allowed to work', 'financially dependent', 'without my permission']), (HOME, MONEY, CONTROL)],
    'recovery of stridhan': [(JEWELLERY, HOME, ['refuses to return', 'won t return', 'not returning', 'get back', 'recover', 'return my', 'withheld'])],
    
    # Safety & Protection
    'stalking': [(['follows me', 'following me', 'tracks me', 'waits outside', 'keeps calling', 'unwanted contact'], ['repeatedly', 'every day', 'everyday', 'keeps', 'again and again', 'despite', 'unwanted', 'on my way home', 'won t stop'])],
    'sexual harassment': [(SEXUAL, ['stranger', 'public', 'street', 'bus', 'train', 'market', 'public transport'])],
    'cyberstalking and repeated online contact': [(ONLINE, ['keeps messaging', 'repeated messages', 'tracks', 'tracking', 'stalking', 'won t stop contacting', 'repeated unwanted contact'])],
    'online impersonation and fake profiles': [(ONLINE, ['fake account', 'fake profile', 'impersonating', 'pretending to be me', 'using my identity', 'using my photo'])],
    'non consensual sharing of intimate images': [(['intimate images', 'private photos', 'private pictures', 'intimate photos', 'nude photos', 'intimate videos'], ['shared', 'posted', 'leaked', 'upload', 'threatens to share', 'threatens to post', 'without my consent'])],
    'sexual assault and immediate support': [(['forced sexual act', 'sexual assault', 'sexually assaulted', 'sexually attacked', 'forced me to have sex', 'sex without my consent'],)],
    'threats of violence': [(THREAT, ['kill me', 'hurt me', 'harm me', 'attack me', 'physical harm', 'violence'])],
}


def matching_context_count(title, phrase_matches):
    """Count satisfied alternative rules using the caller's phrase matcher."""
    return sum(
        all(any(phrase_matches(phrase) for phrase in group) for group in rule)
        for rule in CONTEXT_RULES.get(title, [])
    )

COMPLAINT_TYPE_MAPPING = {
    #Workplace rights
    "workplace sexual harassment": "Workplace Sexual Harassment",
    "maternity benefits": "MAternity Leave or Maternity Benefits Denial",
    "workplace harassment complaint procedure": "Workplace Sexual Harassment",
    "retaliation after reporting harassment": "Workplace Discrimination or Unfair Treatment",
    "equal remuneration and discrimination": "Unequal Pay or Unpaid Wages",
    "dismissal connected with pregnancy": "Maternity Leave or Maternity Benefits Denial",
    "workplace sexual harassment outside office": "Workplace Sexual Harassment",

    #Domestic violence
    "domestic violence protection": "Domestic Violence",
    "economic abuse": "Economic Abuse or Financial Control",
    "physical violence in domestic relationship": "Domestic Violence",
    "threats and emotional abuse at home": "Domestic Violence",
    "threatened eviction from shared household": "Domestic Violence",
    "sexual abuse in domestic relationship": "Domestic Violence",
    "interim protection and urgent relief": "Domestic Violence",

    #Marriage and family
    "maintenance": "Maintenance or Financial Support",
    "child custody and welfare": "Child Custody or Child-Related Concerns",
    "divorce and judicial seperation": None,
    "maintenance for children": "Maintenance or Financial Support",
    "domestic violence and maintenance together": "Domestic Violence",
    "child marriage concerns": None,
    "dowry demands and harassment": "Dowry Harassment",

    #Financial & property rights
    "daughter s inheritance in hindu coparcenary": "Property or Inheritance Rights Denial",
    "stridhan and property control": "Stridhan or Personal Property Withholding",
    "widow inheritance and succession": "Property or Inheritance Rights Denial",
    "women ownership of self acquired property": "Property or Inheritance Rights Denial",
    "property pratition dispute": "Property or Inheritance Rights Denial",
    "financial coercion and control": "Economic Abuse or Financial Control",
    "recovery of stridhan": "Stridhan or Personal Property Withholding",

    #Safety & protection
    "stalking": "Stalking, Threats or Intimidation",
    "sexual harassment": "Sexual Assault or Physical Harassment",
    "cybersecurity and repeated online contact": "Cyber Harassment or Online Abuse",
    "online impersonation and fake profiles": "Cyber Harassment or Online Abuse",
    "non consensual sharing of intimate images": "Cyber Harassment or Online Abuse",
    "sexual assault and immediate support": "Sexual Assault or Physical Harassment",
    "threats of violence": "Stalking, Threats or Intimidation"
}