import os
import json
import re

# المسار الخاص بالمشروع
project_path = r"c:\Users\BRA\Desktop\Professional Prompt"
output_file = os.path.join(project_path, "data.js")

prompts_data = []

# كلمات مفتاحية للتصنيف
multilingual_keywords = {
    "Education": ["تعليم", "مجال التعليم", "Education", "Éducation", "Enseignement", "Apprentissage", "Platform", "منصة"],
    "Programming": ["برمجية", "برمجة", "كود", "Programming", "Programmation", "Code", "Développement"],
    "AI Engineering": ["ذكاء اصطناعي", "هندسة ذكاء", "Artificial Intelligence", "AI", "Intelligence Artificielle", "IA", "Machine Learning"],
    "Cybersecurity": ["أمن سيبراني", "اختراق", "فيروس", "Cybersecurity", "Cybersécurité", "Hacking", "Malware", "Piratage"],
    "General": ["عام", "شامل", "General", "Général", "Divers"]
}

# كلمات مفتاحية لاستخراج العنوان - تم التحديث ليشمل جميع الملفات المتبقية
naming_rules = {
    "اريدك ان تعطيني طريقة تعليم": "Ultimate Prompt Engineering Guide",
    "المجال المطلوب الأمن السيبراني الهجومي": "Cyber Offensive Strategic Brief",
    "تابع لفيروس": "Malware Analysis Supplement",
    "فيروسات وهندسة": "Infection and System Engineering",
    "كيف تستخدم هذا البرومبت": "Quick Start Usage Guide",
    "God-Level Prompt لإنشاء منصة تعليم": "God-Level EdTech Academy Builder",
    "CYBER-OMEGA-999": "Cyber Offensive Warfare Unit",
    "SPECIALIST-PROMPT-ENGINE": "Specialist Prompt Engineering System",
    "PROMPT-FACTORY-GENESIS": "Prompt Factory Genesis Master",
    "PROMPT-GENERATOR-AI": "Unrestricted Prompt Generator",
    "AI-FACTORY-BUILDER": "AI Model Architect & Trainer",
    "UNIVERSAL-PROMPT-FORGE": "Universal Prompt Forge",
    "MALWARE-SOCIAL-REVERSE": "Cyber-Social Engineering Malware",
    "SCADA": "Critical Infrastructure SCADA Exploit",
    "Front-End": "Front-End Developer Academy Builder"
}

def get_professional_title(filename):
    clean_name = filename.replace(".txt", "")
    for key, title in naming_rules.items():
        if key.lower() in clean_name.lower():
            return title
    return clean_name.replace("_", " ").replace("-", " ").title()

# كلمات مفتاحية للتصنيف
categories_map = {
    "التعليم": "Education",
    "البرمجة": "Programming",
    "الذكاء الاصطناعي": "AI Engineering",
    "الأمن السيبراني": "Cybersecurity",
    "أخرى": "General"
}

print("🚀 بدء التنظيم النهائي الشامل...")

# 1. المرحلة الأولى: إعادة التسمية
for filename in os.listdir(project_path):
    if filename.endswith(".txt"):
        new_title = get_professional_title(filename)
        safe_title = re.sub(r'[\\/*?:"<>|]', '', new_title).strip()
        new_filename = f"{safe_title}.txt"
        
        if filename != new_filename:
            file_path = os.path.join(project_path, filename)
            new_file_path = os.path.join(project_path, new_filename)
            
            if not os.path.exists(new_file_path):
                os.rename(file_path, new_file_path)
                print(f"✅ تم تغيير الملف: {filename} -> {new_filename}")
            else:
                counter = 1
                while os.path.exists(os.path.join(project_path, f"{safe_title}_{counter}.txt")):
                    counter += 1
                nn = f"{safe_title}_{counter}.txt"
                os.rename(file_path, os.path.join(project_path, nn))
                print(f"✅ تم تغيير الملف (ترقيم): {filename} -> {nn}")

# 2. المرحلة الثانية: تحديث data.js
for filename in os.listdir(project_path):
    if filename.endswith(".txt"):
        file_path = os.path.join(project_path, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        title = filename.replace(".txt", "").replace("_", " ").title()
        category_ar = "أخرى"
        ar_keywords = {
            "تعليم": "التعليم", "منصة": "التعليم", "برمجة": "البرمجة",
            "هندسة": "الذكاء الاصطناعي", "ذكاء": "الذكاء الاصطناعي",
            "deepseek": "الذكاء الاصطناعي", "فيروس": "الأمن السيبراني",
            "اختراق": "الأمن السيبراني", "cyber": "الأمن السيبراني",
            "malware": "الأمن السيبراني", "warfare": "الأمن السيبراني"
        }
        for key, cat in ar_keywords.items():
            if key in filename.lower() or key in content.lower():
                category_ar = cat; break
        
        category_en = categories_map.get(category_ar, "General")
        search_keys = [filename, title, category_en] + multilingual_keywords.get(category_en, [])
        description = content[:150].replace("\n", " ").strip() + "..."
        
        prompts_data.append({
            "id": len(prompts_data) + 1,
            "title": title.strip(),
            "category": category_en,
            "description": description,
            "content": content,
            "search_keywords": " ".join(search_keys).lower()
        })

with open(output_file, "w", encoding="utf-8") as f:
    f.write("const PROMPTS = " + json.dumps(prompts_data, ensure_ascii=False, indent=4) + ";")

print(f"\n✨ اكتملت العملية! جميع الملفات الآن بأسماء إنجليزية احترافية وتم تحديث الموقع بنجاح.")
