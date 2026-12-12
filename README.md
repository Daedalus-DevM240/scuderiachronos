Project Overview (mi_proyecto_web3)
mi_proyecto_web3 is a Python-based Web3 monitoring and alerting workspace running inside a WSL2 Ubuntu environment with a dedicated virtual environment (.venv) and Git automation hooks under .github. Based on the visible entry point (main.py), package layout (src/core, src/services, src/ui), configuration files (.env, .env.example), and commit history ("Exit after sending report when RUN_ONCE is enabled"), the repository is structured to support both recurring/one-shot reporting runs and continuous alert dispatch.

Core Execution (main.py & src/core)

Coordinates application startup, environment configuration loading, and alert evaluation/reporting cycles (including single-run report exits via flags such as RUN_ONCE).

External Integrations & Alerting (src/services & dbank)

Houses service-layer integrations for fetching Web3/data-bank state (dbank) and dispatching formatted alerts or reports to external destinations.

Interface & Presentation (src/ui)

Contains user-facing interface or formatting components (such as CLI/console views, status displays, or report templates).

Configuration & Automation (.env, .env.example, .github, requirements.txt)

Separates secrets and runtime settings via environment variables, pins Python dependencies in requirements.txt, and supports CI/scheduled workflows through .github.

(Note: Because the internal contents of main.py, src/core, src/services, and src/ui are not shown in the screenshot, specific protocol names, alert triggers, and notification channels reflect the visible directory layout rather than confirmed source code.)

proyecto/
├── src/
│   ├── __init__.py
│   ├── core/
│   ├── services/
│   └── ui/
├── .env.example
├── .gitignore
├── LICENSE
├── main.py
└── requirements.txt


<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/74243aec-d133-4caf-a73b-8f019368e51f" />
