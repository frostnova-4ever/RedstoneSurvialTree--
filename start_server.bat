@echo off
echo [INFO] Syncing data.yaml to data.json...
python scripts\sync_yaml_to_json.py
if %errorlevel% neq 0 (
    echo [ERROR] Sync failed. Please check if data.yaml exists and contains valid YAML.
    pause
    exit /b %errorlevel%
)

echo [INFO] Starting Servers...
cd vue-app
start /B npx vitepress dev docs --port 5174
call npm run dev
