"""Version browser assets together so deployments cannot mix old and new modules."""
import hashlib,json,re
from pathlib import Path
root=Path(__file__).resolve().parent
files=[*sorted(root.glob('*.js')),root/'styles.css']
if (root/'audio/index.json').is_file(): files.append(root/'audio/index.json')
version=hashlib.sha256(b''.join(p.read_bytes() for p in files)).hexdigest()[:16]
for p in root.glob('*.js'):
    s=p.read_text()
    s=re.sub(r"(from\s+['\"]\./[^'\"]+\.js)(['\"])",lambda m:m[1]+'?v='+version+m[2],s)
    p.write_text(s)
p=root/'index.html'
p.write_text(p.read_text().replace('./app.js"','./app.js?v='+version+'"').replace('./styles.css"','./styles.css?v='+version+'"').replace('<head>','<head>\n  <meta name="app-version" content="'+version+'">'))
(root/'version.json').write_text(json.dumps({'version':version}))
