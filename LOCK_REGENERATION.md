Dependency Lock Regeneration

Do not manually edit the lock files.

1. Create a clean production environment

Windows PowerShell:

py -3.12 -m venv .venv-lock
.venv-lock\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip freeze > requirements-lock.txt
deactivate

2. Create a clean development environment

Remove-Item -Recurse -Force .venv-lock
py -3.12 -m venv .venv-lock
.venv-lock\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip freeze > requirements-dev-lock.txt
deactivate

3. Remove the temporary environment

Remove-Item -Recurse -Force .venv-lock

4. Validate the production lock file

py -3.12 -m venv .venv-test
.venv-test\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-lock.txt
python -m compileall app dashboard src scripts
deactivate
Remove-Item -Recurse -Force .venv-test

Notes

Generate lock files from a clean environment.

Do not use pip freeze from the current long-lived development environment.

Avoid committing Windows-only packages unless the application truly requires them.

If deployment targets Linux, regenerate the production lock file in a Linux container or deployment environment.