# money_converter — Run instructions

This small Django project contains a simple offline money converter demo app (`converter`). Below are quick instructions for running and testing on Windows PowerShell.

Prerequisites

- Python 3.8+ installed and on PATH
- (Optional) a virtual environment — recommended
- Django installed (if not using a virtualenv, install globally):

```powershell
pip install django
```

Run the development server

Option A: use the helper script (recommended from repo root)

```powershell
# from C:\Users\admin\Documents\Projects
.\Start-Converter.ps1
```

Option B: run manage.py directly

```powershell
cd .\money_converter
python manage.py runserver
```

Open the app in a browser:

http://127.0.0.1:8000/

Run tests

```powershell
python .\money_converter\manage.py test converter --verbosity 2
```

Notes

- The converter uses static demo rates inside `converter/views.py` for simplicity. To use live rates, implement an API integration and caching layer.
- If you use a virtual environment, activate it before running the commands above.
