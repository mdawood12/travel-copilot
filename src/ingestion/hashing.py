import hashlib

def hash_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def hash_file(file_path):
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()