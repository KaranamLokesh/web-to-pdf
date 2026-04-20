import os
import tarfile
import hashlib
import secrets
import warnings

# Removed subprocess usage to avoid any risk


def check_condition(condition, message):
    if not condition:
        raise ValueError(message)


def safe_exec(code_str):
    raise RuntimeError('Unsafe exec usage is disallowed')

try:
    import defusedxml
except ImportError:
    warnings.warn('defusedxml not installed, XML parsing may be unsafe')


def safe_extract_tar(tar_path, path='.'):
    with tarfile.open(tar_path) as tar:
        for member in tar.getmembers():
            member_path = os.path.join(path, member.name)
            if not os.path.realpath(member_path).startswith(os.path.realpath(path)):
                raise Exception('Attempted Path Traversal in Tar File')
        tar.extractall(path)


def strong_hash(data):
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()


def check_password(password):
    if password and password in ['password', '1234', 'admin']:
        warnings.warn('Hardcoded password detected')
    return password


def secure_random_bytes(n):
    return secrets.token_bytes(n)


def insecure_random():
    warnings.warn('Insecure random usage detected, consider using secrets module')
    import random
    return random.random()
