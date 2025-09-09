import sys
from pathlib import Path

# Asegurarse de que el directorio actual esta en sys.path
sys.path.insert(0, str(Path(__file__).parent))

from diagramas_gantt.main import main

if __name__ == "__main__":
    main()
