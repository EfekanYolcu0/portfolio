#!/usr/bin/env python3
"""
Portfolio Websitesi - Kişisel Tanıtım Sayfası
"""
from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Projeler verisi
PROJECTS = [
    {
        "id": 1,
        "title": "Görev Takip Uygulaması",
        "description": "Modern bir görev yönetim sistemi. Flask tabanlı bir web uygulamasıdır. Kullanıcılar görev oluşturabilir, düzenleyebilir ve takip edebilir.",
        "tech": ["Python", "Flask", "SQLite", "Bootstrap 5"],
        "github": "https://github.com/bionluk/portfolio-tracker",
        "status": "tamamlanmis"
    },
    # Diğer projeler eklenebilir
]

@app.route('/')
def index():
    return render_template('index.html', projects=PROJECTS)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    project = next((p for p in PROJECTS if p['id'] == project_id), None)
    if project:
        return render_template('project.html', project=project)
    return "Proje bulunamadı", 404

if __name__ == '__main__':
    app.run(debug=True)