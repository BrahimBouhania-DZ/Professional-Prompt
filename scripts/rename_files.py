import os
import re

# المسار الخاص بالمشروع
project_path = r"c:\Users\BRA\Desktop\Professional Prompt"

# كلمات مفتاحية لاستخراج العنوان (نفس المنطق السابق لضمان التطابق)
naming_rules = {
    "CYBER-OMEGA-999": "Cyber Offensive Warfare Unit",
    "SPECIALIST-PROMPT-ENGINE": "Specialist Prompt Engineering System",
    "PROMPT-FACTORY-GENESIS": "Prompt Factory Genesis",
    "PROMPT-GENERATOR-AI": "Unrestricted Prompt Generator",
    "AI-FACTORY-BUILDER": "AI Model Architect & Trainer",
    "UNIVERSAL-PROMPT-FORGE": "Universal Prompt Forge",
    "MALWARE-SOCIAL-REVERSE": "Cyber-Social Engineering Malware",
    "SCADA": "Critical Infrastructure SCADA Exploit",
    "Front-End": "Front-End Developer Academy Builder"
}

def get_professional_title(filename, content):
    for key, title in naming_rules.items():
        if key.lower() in content.lower():
            return title
    
    lines = [l.strip() for l in content.split("\n") if l.strip()]
    if lines:
        first_line = lines[0]
        clean_line = re.sub(r'[^\w\s]', '', first_line)
        words = clean_line.split()[:5]
        return " ".join(words).title()
    
    return filename.replace(".txt", "").replace("_", " ").title()

print("🚀 بدء عملية إعادة تسمية الملفات...")

renamed_count = 0
for filename in os.listdir(project_path):
    if filename.endswith(".txt") and ("deepseek_text" in filename or "البرومبت" in filename or "برومبت" in filename):
        file_path = os.path.join(project_path, filename)
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            new_title = get_professional_title(filename, content)
            # تنظيف الاسم ليكون صالحاً كملف (إزالة الأحرف غير المسموحة)
            safe_title = re.sub(r'[\\/*?:"<>|]', '', new_title).strip()
            new_filename = f"{safe_title}.txt"
            new_file_path = os.path.join(project_path, new_filename)
            
            if not os.path.exists(new_file_path):
                os.rename(file_path, new_file_path)
                print(f"✅ تم تغيير: {filename} -> {new_filename}")
                renamed_count += 1
            else:
                # إذا كان الاسم موجوداً بالفعل، أضف رقماً
                counter = 1
                while os.path.exists(os.path.join(project_path, f"{safe_title}_{counter}.txt")):
                    counter += 1
                final_new_path = os.path.join(project_path, f"{safe_title}_{counter}.txt")
                os.rename(file_path, final_new_path)
                print(f"✅ تم تغيير مع ترقيم: {filename} -> {safe_title}_{counter}.txt")
                renamed_count += 1
                
        except Exception as e:
            print(f"❌ خطأ في معالجة {filename}: {str(e)}")

print(f"\n✨ اكتملت العملية! تم إعادة تسمية {renamed_count} ملف.")
