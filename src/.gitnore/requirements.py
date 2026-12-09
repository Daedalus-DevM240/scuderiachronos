cat <<'EOF' > requirements.txt
fastapi
uvicorn
jinja2
aiohttp
python-dotenv
apscheduler

cat <<'EOF' > .gitignore
.env
.venv/
__pycache__/
*.pyc
