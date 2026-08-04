#!/usr/bin/env python3
"""
WSAL Backend — Hugging Face Spaces Deployment Script
=====================================================
يرفع backend مشروع وصال على Hugging Face Spaces مجاناً
"""

import os
import sys
import subprocess

def install_package(package):
    """Install a Python package if not already installed."""
    try:
        __import__(package.replace("-", "_"))
    except ImportError:
        print(f"[INFO] Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Install required packages first
install_package("huggingface_hub")

from huggingface_hub import HfApi, login
import getpass

# ─────────────────────────────────────────────
#  BANNER
# ─────────────────────────────────────────────
print("""
╔══════════════════════════════════════════════════╗
║    🦯 WSAL Backend — Hugging Face Spaces Deploy  ║
╚══════════════════════════════════════════════════╝
""")

# ─────────────────────────────────────────────
#  STEP 1: Get user info
# ─────────────────────────────────────────────
print("📋 الخطوة 1: معلومات الحساب")
print("─" * 40)
print("احصل على Token من: https://huggingface.co/settings/tokens")
print("(نوع الـ Token: Write)\n")

hf_token = getpass.getpass("🔑 ادخل HF Token: ").strip()
hf_username = input("👤 ادخل اسم المستخدم على HF: ").strip()
hf_space_name = input("📦 ادخل اسم الـ Space (مثلاً: wsal-backend): ").strip()

if not all([hf_token, hf_username, hf_space_name]):
    print("[ERROR] كل البيانات مطلوبة!")
    sys.exit(1)

repo_id = f"{hf_username}/{hf_space_name}"
space_url = f"https://huggingface.co/spaces/{repo_id}"
api_url = f"https://{hf_username}-{hf_space_name}.hf.space"

# ─────────────────────────────────────────────
#  STEP 2: Login
# ─────────────────────────────────────────────
print("\n📋 الخطوة 2: تسجيل الدخول")
print("─" * 40)
try:
    login(token=hf_token)
    api = HfApi(token=hf_token)
    print("✅ تسجيل الدخول ناجح!")
except Exception as e:
    print(f"[ERROR] فشل تسجيل الدخول: {e}")
    sys.exit(1)

# ─────────────────────────────────────────────
#  STEP 3: Create Space
# ─────────────────────────────────────────────
print("\n📋 الخطوة 3: إنشاء الـ Space")
print("─" * 40)
try:
    api.create_repo(
        repo_id=repo_id,
        repo_type="space",
        space_sdk="docker",
        private=False,
        exist_ok=True
    )
    print(f"✅ تم إنشاء الـ Space: {space_url}")
except Exception as e:
    print(f"[ERROR] فشل إنشاء الـ Space: {e}")
    sys.exit(1)

# ─────────────────────────────────────────────
#  STEP 4: Upload Files
# ─────────────────────────────────────────────
print("\n📋 الخطوة 4: رفع الملفات")
print("─" * 40)

# Get the directory of this script
script_dir = os.path.dirname(os.path.abspath(__file__))

def upload_file(local_path, remote_path, description=""):
    """Upload a single file to HF Space."""
    full_path = os.path.join(script_dir, local_path)
    if os.path.exists(full_path):
        try:
            api.upload_file(
                path_or_fileobj=full_path,
                path_in_repo=remote_path,
                repo_id=repo_id,
                repo_type="space"
            )
            print(f"  ✅ {description or local_path}")
            return True
        except Exception as e:
            print(f"  ❌ فشل رفع {local_path}: {e}")
            return False
    else:
        print(f"  ⚠️  الملف غير موجود: {local_path}")
        return False

# Upload README (REQUIRED by HF Spaces)
print("\n📄 رفع الـ README...")
upload_file("README_HF.md", "README.md", "README.md (HF Config)")

# Upload core files
print("\n📄 رفع الملفات الأساسية...")
upload_file("Dockerfile",       "Dockerfile",       "Dockerfile")
upload_file("requirements.txt", "requirements.txt", "requirements.txt")
upload_file("main.py",          "main.py",          "main.py")
upload_file("setup.py",         "setup.py",         "setup.py")

# Upload app directory
print("\n📁 رفع مجلد app/ ...")
app_dir = os.path.join(script_dir, "app")
if os.path.exists(app_dir):
    try:
        api.upload_folder(
            folder_path=app_dir,
            path_in_repo="app",
            repo_id=repo_id,
            repo_type="space",
            ignore_patterns=["__pycache__", "*.pyc", "*.pyo", "*.pyd"]
        )
        print("  ✅ app/ directory")
    except Exception as e:
        print(f"  ❌ فشل رفع app/: {e}")
else:
    print("  ⚠️  مجلد app/ غير موجود!")

# ─────────────────────────────────────────────
#  DONE!
# ─────────────────────────────────────────────
print(f"""
╔══════════════════════════════════════════════════╗
║                  🎉 تم الرفع بنجاح!              ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  📊 Space URL:                                   ║
║  {space_url:<48}║
║                                                  ║
║  🌐 API URL:                                     ║
║  {api_url:<48}║
║                                                  ║
║  📖 Docs:                                        ║
║  {api_url + "/docs":<48}║
║                                                  ║
║  ⏳ أول بناء بياخد 5-15 دقيقة                    ║
╚══════════════════════════════════════════════════╝

💡 تابع البناء من هنا:
   {space_url}
""")
