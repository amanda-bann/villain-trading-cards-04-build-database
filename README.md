# Quick Start Checklist

- Check Python version (Mac: `python3 --version`, Windows: `python --version`)
- Create virtual environment (`python3 -m venv venv` on Mac, `python -m venv venv` on Windows)
- Activate virtual environment (`source venv/bin/activate` on Mac, `venv\Scripts\activate` on Windows)
- Install dependencies (`python -m pip install --upgrade pip` then `python -m pip install Flask Flask-SQLAlchemy`)
- Run app (`flask run`)
- Open app in browser (http://127.0.0.1:5000/)
- Stop server (`Ctrl+C`) and deactivate environment (`deactivate`)

# Install Python

Check whether Python is installed:

Mac:
```bash
python3 --version
```

Windows:
```bash
python --version
```

Use Python 3.8 or newer. Python 3.11 works well for this project.

If Python is not installed on Windows, follow this setup guide: [information](https://docs.google.com/document/d/14diNu_g6uhouBscRt8zIezolANTRQA6HobKRP4Lgu5Q/copy).

# Set Up The Project Environment

Run this project inside a virtual environment.

Create the environment:

Mac:
```bash
python3 -m venv venv
```

Windows:
```bash
python -m venv venv
```

Activate the environment:

Mac:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

After activation, your terminal prompt should start with `(venv)`.

Install dependencies:
```bash
python -m pip install --upgrade pip
python -m pip install Flask Flask-SQLAlchemy
```

You should now see a `venv` folder in the project.

# Reuse Dependencies In Future Projects

Create a requirements file:
```bash
echo "Flask\nFlask-SQLAlchemy" > requirements.txt
```

Install from that file in any future project:
```bash
python -m pip install -r requirements.txt
```

# Run The App

Run without debugger:
```bash
flask run
```

Run with debugger:
```bash
flask run --debug
```

App URL:
http://127.0.0.1:5000/

Stop the server with `Ctrl+C`.

When you are done, deactivate the virtual environment:
```bash
deactivate
```
