import os
import zipfile

PROJECT_NAME = 'multi_agent_mvp'

# 创建文件夹结构和示例文件
os.makedirs(f'{PROJECT_NAME}/backend', exist_ok=True)
os.makedirs(f'{PROJECT_NAME}/frontend/src/components', exist_ok=True)
os.makedirs(f'{PROJECT_NAME}/frontend/src/services', exist_ok=True)
os.makedirs(f'{PROJECT_NAME}/scripts', exist_ok=True)

# backend/main.py
with open(f'{PROJECT_NAME}/backend/main.py', 'w', encoding='utf-8') as f:
    f.write("""
from fastapi import FastAPI
from backend import agents

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "ok"}
""")

# backend/requirements.txt
with open(f'{PROJECT_NAME}/backend/requirements.txt', 'w', encoding='utf-8') as f:
    f.write("""
fastapi
uvicorn
openai
sqlite3
""")

# frontend/package.json
with open(f'{PROJECT_NAME}/frontend/package.json', 'w', encoding='utf-8') as f:
    f.write("""
{
  "name": "frontend",
  "version": "1.0.0",
  "dependencies": {
    "react": "^18.0.0",
    "react-dom": "^18.0.0"
  },
  "scripts": {
    "start": "react-scripts start"
  }
}
""")

# frontend/src/App.js
with open(f'{PROJECT_NAME}/frontend/src/App.js', 'w', encoding='utf-8') as f:
    f.write("""
import React from 'react';
function App() {
  return <div>多 Agent 协同运营自动化系统 MVP 前端</div>;
}
export default App;
""")

# scripts/start_backend.sh
with open(f'{PROJECT_NAME}/scripts/start_backend.sh', 'w', encoding='utf-8') as f:
    f.write("""
#!/bin/bash
cd ../backend
uvicorn main:app --reload
""")

# scripts/start_frontend.sh
with open(f'{PROJECT_NAME}/scripts/start_frontend.sh', 'w', encoding='utf-8') as f:
    f.write("""
#!/bin/bash
cd ../frontend
npm install
npm start
""")

# README.md
with open(f'{PROJECT_NAME}/README.md', 'w', encoding='utf-8') as f:
    f.write("""
# 多 Agent 协同运营自动化系统 MVP

运行 ./scripts/start_backend.sh 启动后端，./scripts/start_frontend.sh 启动前端。
""")

# 打包成 zip
zipf = zipfile.ZipFile(f'{PROJECT_NAME}.zip', 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk(PROJECT_NAME):
    for file in files:
        zipf.write(os.path.join(root, file), os.path.relpath(os.path.join(root, file), PROJECT_NAME))
zipf.close()

print(f'{PROJECT_NAME}.zip 已生成，可直接下载和运行！')