import tarfile
import os
from defusedxml.ElementTree import parse as safe_parse

# Secure tarfile extraction

def is_within_directory(directory, target):
    abs_directory = os.path.abspath(directory)
    abs_target = os.path.abspath(target)

    prefix = os.path.commonprefix([abs_directory, abs_target])
    return prefix == abs_directory


def safe_extract(tar, path="."):
    for member in tar.getmembers():
        member_path = os.path.join(path, member.name)
        if not is_within_directory(path, member_path):
            raise Exception("Attempted Path Traversal in Tar File")
    tar.extractall(path)


def extract_tarfile(filename, path="."):
    with tarfile.open(filename) as tar:
        safe_extract(tar, path)


def parse_xml_securely(xml_file):
    # Uses defusedxml to prevent XML External Entity (XXE) attacks
    try:
        tree = safe_parse(xml_file)
        return tree
    except Exception as e:
        raise RuntimeError(f"Failed to parse XML securely: {e}")

# Replace weak hashers with hashlib.sha256
import hashlib

def secure_hash(data: bytes) -> str:
    hasher = hashlib.sha256()
    hasher.update(data)
    return hasher.hexdigest()

# Replace assert statements with proper error handling

def assert_condition(condition, message):
    if not condition:
        raise ValueError(message)

# subprocess call example with input sanitization and no shell=True
import subprocess

def run_command(command: list):
    # command must be a list of program and arguments
    if not isinstance(command, list):
        raise TypeError("Command must be a list")

    # Additional validation can be applied here

    try:
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Command '{' '.join(command)}' failed with {e.returncode}: {e.stderr}")

# Safely replace exec usage with function execution

def safe_exec(code, globals=None, locals=None):
    # Example safe exec wrapper - only allow expression evaluation
    # Do not use this with untrusted inputs
    import ast
    node = ast.parse(code, mode='exec')
    for stmt in node.body:
        if not isinstance(stmt, (ast.Expr, ast.Assign)):
            raise ValueError("Unsafe code detected")
    exec(code, globals, locals)

# tqdm integration example for progress bars
from tqdm import tqdm

def process_urls(urls):
    for url in tqdm(urls, desc="Processing URLs"):
        # Placeholder for URL processing logic
        process_url(url)


def process_url(url: str):
    # Simulated URL processing function
    pass
