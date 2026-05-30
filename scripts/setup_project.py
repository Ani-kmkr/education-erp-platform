from pathlib import Path

PROJECT_NAME ="EducationERP"

folders = [
    "docs",
    "docs/erd",
    "database",
    "models",
    "migrations",
    "tests",
    "scripts",
    "ui",
    "reports",
]

files = {"main.py": "", 
         "requirements.txt": "",
         "README.md": "# Education ERP Platform\n",
         ".gitignore": """__pycache__/
*.pyc
.env
.vscode/
.idea/
""",

    "database/__init__.py": "",
    "database/database.py": """from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:password@localhost/education_erp"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
""",

    "models/__init__.py": "",

    "docs/business_requirements.md": "# Business Requirements\n",
    "docs/data_dictionary.md": "# Data Dictionary\n",
    "docs/architecture.md": "# Architecture\n",

    "tests/__init__.py": "",
}

root = Path(".")
root.mkdir(exist_ok=True)

for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)

for file_path, content in files.items():
    file = root / file_path
    file.parent.mkdir(parents=True, exist_ok=True)

    if not file.exists():
        file.write_text(content)

print(f"Project '{PROJECT_NAME}' has been set up with the specified structure.")