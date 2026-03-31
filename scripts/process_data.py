import os
import json
import re

# المسار الخاص بالمشروع
project_path = r"c:\Users\BRA\Desktop\Professional Prompt"
output_file = os.path.join(project_path, "data.js")

prompts_data = []

# كلمات مفتاحية للتصنيف والبحث المتقدم
multilingual_keywords = {
    "Education": ["تعليم", "مجال التعليم", "Education", "Éducation", "Enseignement", "Apprentissage", "Platform", "منصة"],
    "Programming": ["برمجية", "برمجة", "كود", "Programming", "Programmation", "Code", "Développement"],
    "AI Engineering": ["ذكاء اصطناعي", "هندسة ذكاء", "Artificial Intelligence", "AI", "Intelligence Artificielle", "IA", "Machine Learning"],
    "Cybersecurity": ["أمن سيبراني", "اختراق", "فيروس", "Cybersecurity", "Cybersécurité", "Hacking", "Malware", "Piratage"],
    "General": ["عام", "شامل", "General", "Général", "Divers"]
}

# كلمات مفتاحية لاستخراج العنوان
naming_rules = {
    "CYBER-OMEGA-999": "Cyber Offensive Warfare Unit",
    "SPECIALIST-PROMPT-ENGINE": "Specialist Prompt Engineering System",
    "PROMPT-FACTORY-GENESIS": "Prompt Factory Genesis (Master)",
    "PROMPT-GENERATOR-AI": "Unrestricted Prompt Generator",
    "AI-FACTORY-BUILDER": "AI Model Architect & Trainer",
    "UNIVERSAL-PROMPT-FORGE": "Universal Prompt Forge",
    "MALWARE-SOCIAL-REVERSE": "Cyber-Social Engineering Malware",
    "SCADA": "Critical Infrastructure (SCADA) Exploit",
    "Front-End": "Front-End Developer Academy Builder"
}

def get_professional_title(filename, content):
    # البحث عن كلمات تمييز في المحتوى
    for key, title in naming_rules.items():
        if key.lower() in content.lower():
            return title
    
    # إذا لم يوجد مفتاح، استخدم أول جملة أو أول 5 كلمات من المحتوى كعنوان مؤقت
    lines = [l.strip() for l in content.split("\n") if l.strip()]
    if lines:
        first_line = lines[0]
        # إزالة الرموز والأرقام
        clean_line = re.sub(r'[^\w\s]', '', first_line)
        words = clean_line.split()[:5]
        return " ".join(words).title()
    
    return filename.replace(".txt", "").replace("_", " ").title()

# كلمات مفتاحية للتصنيف
categories_map = {
    "التعليم": "Education",
    "البرمجة": "Programming",
    "الذكاء الاصطناعي": "AI Engineering",
    "الأمن السيبراني": "Cybersecurity",
    "أخرى": "General"
}

for filename in os.listdir(project_path):
    if filename.endswith(".txt"):
        file_path = os.path.join(project_path, filename)
        
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # استخراج عنوان احترافي بناءً على التحليل
        title = get_professional_title(filename, content)
        
        # تحديد الفئة (عربي مؤقتاً ثم تحويلها)
        category_ar = "أخرى"
        ar_keywords = {
            "تعليم": "التعليم",
            "منصة": "التعليم",
            "برمجة": "البرمجة",
            "هندسة": "الذكاء الاصطناعي",
            "ذكاء": "الذكاء الاصطناعي",
            "deepseek": "الذكاء الاصطناعي",
            "فيروس": "الأمن السيبراني",
            "اختراق": "الأمن السيبراني",
            "cyber": "الأمن السيبراني",
            "malware": "الأمن السيبراني"
        }
        
        for key, cat in ar_keywords.items():
            if key in filename.lower() or key in content.lower():
                category_ar = cat
                break
        
        category_en = categories_map.get(category_ar, "General")
        
        # تجميع كلمات البحث
        search_keys = [filename, title, category_en] + multilingual_keywords.get(category_en, [])
        
        # استخراج الوصف
        description = content[:150].replace("\n", " ").strip() + "..."
        
        prompts_data.append({
            "id": len(prompts_data) + 1,
            "title": title.strip(),
            "category": category_en,
            "description": description,
            "content": content,
            "search_keywords": " ".join(search_keys).lower()
        })

# حفظ البيانات في ملف JS
with open(output_file, "w", encoding="utf-8") as f:
    f.write("const PROMPTS = " + json.dumps(prompts_data, ensure_ascii=False, indent=4) + ";")

print(f"✅ تم تحليل {len(prompts_data)} ملفات واستخلاص عناوين احترافية ودعم كامل للبحث.")
