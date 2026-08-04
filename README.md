# 🦯 WSAL — مساعد الذكاء الاصطناعي للمكفوفين

<div align="center">

![WSAL Logo](https://img.shields.io/badge/WSAL-AI%20Assistant-blueviolet?style=for-the-badge&logo=flutter)
![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?style=flat&logo=flutter)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat&logo=fastapi)
![PyTorch](https://img.shields.io/badge/PyTorch-2.3-EE4C2C?style=flat&logo=pytorch)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

**تطبيق ذكاء اصطناعي متكامل لمساعدة المكفوفين على التفاعل مع العالم**

</div>

---

## 📌 نظرة عامة

**WSAL** هو نظام متكامل يتكون من:
- 📱 **تطبيق Flutter** — واجهة مستخدم مُحسَّنة للمكفوفين مع دعم كامل للصوت والاهتزاز
- ⚙️ **FastAPI Backend** — خادم REST API يُنسّق عمليات الذكاء الاصطناعي
- 🧠 **محرك AI** — نماذج متخصصة (BLIP, YOLO, Whisper, MiDaS, FaceNet)

---

## 🏗️ هيكل المشروع

```
wsal/
├── flutter_app/          # 📱 تطبيق Flutter
│   ├── lib/
│   │   ├── core/         # الأساسيات (Router, Network, Errors)
│   │   ├── features/     # الميزات (7 features بـ Clean Architecture)
│   │   ├── services/     # خدمات الجهاز (TTS, STT, Camera)
│   │   ├── shared/       # Widgets مشتركة
│   │   ├── screens/      # شاشات رئيسية
│   │   └── providers/    # حالة عامة
│   └── pubspec.yaml
│
├── backend/              # ⚙️ FastAPI Backend
│   ├── app/
│   │   ├── routers/      # REST API Endpoints
│   │   ├── services/     # منطق الأعمال
│   │   ├── models/       # Pydantic Schemas
│   │   ├── utils/        # أدوات مشتركة
│   │   └── ai/           # محرك الذكاء الاصطناعي
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
│
└── README.md             # هذا الملف
```

---

## ✨ الميزات الرئيسية

| الميزة | الوصف | النموذج |
|--------|--------|---------|
| 📷 **وصف المشهد** | وصف تفصيلي للبيئة المحيطة | BLIP-2 |
| 🔍 **كشف الأشياء** | تحديد الأشياء بدقة عالية | YOLOv8 |
| 📄 **قراءة النص** | استخراج النصوص من الصور | EasyOCR + TrOCR |
| 🎙️ **المساعد الصوتي** | أسئلة وأجوبة باللغة العربية | Whisper + LLM |
| 🧭 **مساعدة التنقل** | تحذير من العوائق وتوجيه المسار | MiDaS + YOLO |
| 👤 **التعرف على الوجوه** | تعريف الأشخاص المعروفين | FaceNet |

---

## 🚀 تشغيل المشروع

### 1. Backend (FastAPI)

```bash
cd backend

# إنشاء بيئة افتراضية
python -m venv venv
venv\Scripts\activate  # Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# نسخ ملف البيئة
copy .env.example .env

# تشغيل الخادم
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API Docs: http://localhost:8000/docs

### 2. Flutter App

```bash
cd flutter_app

# تثبيت المكتبات
flutter pub get

# توليد ملفات Riverpod
dart run build_runner build

# تشغيل على جهاز/محاكي
flutter run
```

### 3. Docker (الكل دفعة واحدة)

```bash
cd backend
docker-compose up --build
```

---

## 🌐 REST API

| Method | Endpoint | الوصف |
|--------|----------|--------|
| `POST` | `/api/v1/ai/describe-scene` | وصف المشهد |
| `POST` | `/api/v1/ai/detect-objects` | كشف الأشياء |
| `POST` | `/api/v1/ai/read-text` | قراءة النص |
| `POST` | `/api/v1/ai/voice-query` | الاستعلام الصوتي |
| `POST` | `/api/v1/ai/navigation-assist` | مساعدة التنقل |
| `POST` | `/api/v1/ai/recognize-face` | التعرف على الوجه |
| `POST` | `/api/v1/ai/register-face` | تسجيل وجه جديد |
| `GET` | `/api/v1/health` | فحص حالة الخادم |

---

## 🧠 نماذج الذكاء الاصطناعي

| النموذج | المهمة | الإطار |
|---------|--------|--------|
| BLIP-2 | Image Captioning | HuggingFace |
| YOLOv8n | Object Detection | Ultralytics |
| EasyOCR | Text Extraction | OpenCV |
| Whisper Small | Speech-to-Text | OpenAI |
| Phi-3 / TinyLLaMA | Q&A | HuggingFace |
| MiDaS v3 | Depth Estimation | PyTorch Hub |
| FaceNet | Face Recognition | facenet-pytorch |

---

## ♿ إمكانية الوصول

- ✅ جميع العناصر تحتوي على `Semantics` labels
- ✅ أزرار بحجم لا يقل عن 64×64dp
- ✅ قراءة صوتية تلقائية لكل شاشة
- ✅ أنماط اهتزاز للتغذية الراجعة
- ✅ دعم اللغة العربية كاملاً
- ✅ وضع التباين العالي

---

## 📋 المتطلبات

### Flutter
- Flutter SDK >= 3.3.0
- Dart >= 3.3.0
- Android SDK 21+ / iOS 13+

### Backend
- Python >= 3.11
- CUDA 11.8+ (اختياري، للتسريع بـ GPU)
- Redis (للتخزين المؤقت)

---

## 👥 المساهمة

```bash
git clone https://github.com/your-org/wsal.git
git checkout -b feature/my-feature
git commit -m "feat: add amazing feature"
git push origin feature/my-feature
```

---

## 📄 الترخيص

MIT License — © 2024 WSAL Team
