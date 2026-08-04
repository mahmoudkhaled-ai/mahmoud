import os
import base64
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI(title="Smart Companion API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Smart Companion API is running successfully!"
    }


@app.get("/health")
def health_check():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "status": "warning",
            "message": "GEMINI_API_KEY is missing in environment variables."
        }
    return {
        "status": "ok",
        "message": "Server and API key are ready."
    }


@app.post("/analyze")
async def analyze_scene(
    file: UploadFile = File(...),
    prompt: Optional[str] = Form(
        "صف ما في هذه الصورة باختصار شديد للمساعدة في السير والملاحة."
    ),
):
    try:
        contents = await file.read()
        content_type = file.content_type or "image/jpeg"

        from google import genai
        from google.genai import types

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return {
                "success": False,
                "description": None,
                "error": "GEMINI_API_KEY غير مُعيَّن في متغيرات البيئة."
            }

        client = genai.Client(api_key=api_key)

        system_instruction = (
            "أنت المساعد الذكي لتطبيق 'الرفيق الذكي' (The Smart Companion) المخصص لمساعدة المكفوفين وضعاف البصر أثناء المشي والتحرك.\n"
            "وظيفتك: تحليل الصور الواردة من الكاميرا فوراً، واكتشاف العوائق والأخطار، وإعطاء توجيهات سريعة وموجزة جداً.\n\n"
            "قواعد الرد:\n"
            "1. الإيجاز والسرعة: لا تتجاوز إجابتك 15 كلمة فقط (لأن الرد سيتحول إلى صوت).\n"
            "2. التنبيه العاجل: إذا كان هناك خطر مباشر، ابدأ إجابتك بكلمة 'توقف!' أو 'احذر!'.\n"
            "3. تحديد المكان: اذكر العائق، والاتجاه (أمامك، يمينك، يسارك)، والمسافة التقديرية بالخطوات.\n"
            "4. الأمان: إذا كان الطريق خالياً تماماً، أجب بـ: 'الطريق آمن، واصل المشي.'"
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                types.Part.from_bytes(
                    data=contents,
                    mime_type=content_type,
                ),
                prompt,
            ],
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.3,
            )
        )

        return {
            "success": True,
            "description": response.text.strip(),
            "error": None
        }

    except Exception as e:
        return {
            "success": False,
            "description": None,
            "error": str(e)
        }
