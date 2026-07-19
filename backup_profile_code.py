import os, zipfile, time

src = r"C:\Users\work more\AppData\Local\hermes\profiles\code"
out_dir = r"C:\Users\work more\Desktop\hermes_code_backup"
archive_name = f"hermes_profile_code_{time.strftime('%Y%m%d_%H%M%S')}.zip"
archive = os.path.join(out_dir, archive_name)

exclude_dirs = {'audio_cache', 'image_cache', 'cache', 'logs', 'hooks', 'pairing', 'pets', 'plans', 'platforms', 'skins', 'workspace', 'home', 'gateway-service', '__pycache__', '.git', 'node_modules', 'venv'}
exclude_exts = {'.lock', '.tmp'}
max_size = 100 * 1024 * 1024

os.makedirs(out_dir, exist_ok=True)
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(src):
        rel_parts = root[len(src):].lstrip('\\').split('\\') if root != src else []
        dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith('.')]
        for f in files:
            if f.startswith('.'): continue
            if any(f.endswith(e) for e in exclude_exts): continue
            path = os.path.join(root, f)
            try:
                if os.path.getsize(path) > max_size: continue
            except: continue
            arc = 'profiles/code/' + '/'.join(rel_parts + [f])
            zf.write(path, arc)

print(archive)
print(f"size:{os.path.getsize(archive)}")
