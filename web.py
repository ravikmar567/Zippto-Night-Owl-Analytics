import base64
from pathlib import Path
Path('Dashboard.html').write_text(Path('template.html').read_text().replace('PAYLOAD',base64.b64encode(Path('dashboard.csv.gz').read_bytes()).decode()))
