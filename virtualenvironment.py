A Python virtual environment is an isolated directory that contains its own Python interpreter, standard libraries,
and independent set of installed packages. It prevents dependency version conflicts between different projects
and avoids modifying your system-wide global Python installation.Quick Start GuideHere is how to create, use, and
manage an isolated space using Python's built-in venv module:1. Navigate and CreateOpen your terminal or command prompt,
change to your project directory, and run the creation
command:macOS / Linux: python3 -m venv .venvWindows: python -m venv .venv2. 
Activate the EnvironmentYou must activate the environment to ensure your terminal uses this 
local isolated instance:macOS / Linux (bash/zsh): source .venv/bin/activateWindows 
(Command Prompt): .venv\Scripts\activate.batWindows (PowerShell): .venv\Scripts\Activate.ps1Visual indicator: 
Your terminal prompt will change to show (.venv) at the beginning.3. Install PackagesWith the environment active,
use pip to install packages locally without administrative or global changes:pip install <package_name>4. 
DeactivateWhen you are done working on your project, return to your global system Python by running:deactivate.

Managing Dependencies

To ensure your code runs reliably on other machines, track your installed tools
:Save dependencies: pip freeze > requirements.txt creates a shareable list of packages.
Recreate environment: pip install -r requirements.txt installs that precise package list on a new setup.