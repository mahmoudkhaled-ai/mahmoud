@echo off
echo ================================================
echo    WSAL Backend - Hugging Face Spaces Deploy
echo ================================================
echo.

:: Check if git is installed
git --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Git غير مثبت! حمله من: https://git-scm.com/
    pause
    exit /b 1
)

:: Check if huggingface_hub is installed
python -c "import huggingface_hub" >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [INFO] Installing huggingface_hub...
    pip install huggingface_hub
)

:: Ask for HF username
set /p HF_USERNAME="ادخل اسم المستخدم على Hugging Face: "
set /p HF_SPACE_NAME="ادخل اسم الـ Space (مثلاً: wsal-backend): "

echo.
echo [INFO] Logging in to Hugging Face...
echo [INFO] سيطلب منك token - احصل عليه من: https://huggingface.co/settings/tokens
huggingface-cli login

echo.
echo [INFO] Creating Hugging Face Space...
python -c "
from huggingface_hub import HfApi
api = HfApi()
api.create_repo(
    repo_id='%HF_USERNAME%/%HF_SPACE_NAME%',
    repo_type='space',
    space_sdk='docker',
    private=False,
    exist_ok=True
)
print('Space created successfully!')
"

echo.
echo [INFO] Renaming README for HF Spaces...
copy README_HF.md README.md.hf

echo.
echo [INFO] Uploading files to Hugging Face Space...
python -c "
from huggingface_hub import HfApi
import os

api = HfApi()
repo_id = '%HF_USERNAME%/%HF_SPACE_NAME%'

# Upload README (required by HF)
api.upload_file(
    path_or_fileobj='README_HF.md',
    path_in_repo='README.md',
    repo_id=repo_id,
    repo_type='space'
)

# Upload main files
files_to_upload = [
    'Dockerfile',
    'requirements.txt', 
    'main.py',
    'setup.py',
]

for f in files_to_upload:
    if os.path.exists(f):
        api.upload_file(
            path_or_fileobj=f,
            path_in_repo=f,
            repo_id=repo_id,
            repo_type='space'
        )
        print(f'Uploaded: {f}')

# Upload app directory
api.upload_folder(
    folder_path='app',
    path_in_repo='app',
    repo_id=repo_id,
    repo_type='space',
    ignore_patterns=['__pycache__', '*.pyc', '*.pyo']
)
print('Uploaded: app/ directory')

print()
print('========================================')
print(f'SUCCESS! Your API is live at:')
print(f'https://%HF_USERNAME%-%HF_SPACE_NAME%.hf.space')
print(f'Docs: https://%HF_USERNAME%-%HF_SPACE_NAME%.hf.space/docs')
print('========================================')
print('Note: First build takes 5-10 minutes!')
"

echo.
echo ================================================
echo    Done! Check your Space at:
echo    https://huggingface.co/spaces/%HF_USERNAME%/%HF_SPACE_NAME%
echo ================================================
pause
