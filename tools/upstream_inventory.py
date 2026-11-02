"""Verify immutable upstream inputs and regenerate a discovery catalog (no imports)."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'upstream/snapshot'
LIBRARY = json.loads((ROOT / 'compatibility.json').read_text())['package'].removeprefix('jittor-')

def inventory(root):
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink():
            raise ValueError('Symlinks are not allowed: ' + str(path))
        if path.is_file():
            result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result

def check(root=SNAPSHOT, lock=None):
    lock = lock or json.loads((ROOT / 'upstream/lock.json').read_text())
    actual = inventory(root)
    if not lock.get('files_sha256') or actual != lock['files_sha256']:
        raise ValueError('Upstream snapshot differs: changed, missing or unexpected files')
    return lock

def export_names(tree, source):
    declarations = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)
                    and any(isinstance(target, ast.Name) and target.id == '__all__' for target in node.targets)]
    mutations = [node for node in ast.walk(tree)
                 if (isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name) and node.target.id == '__all__')
                 or (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                     and isinstance(node.func.value, ast.Name) and node.func.value.id == '__all__')]
    if len(declarations) != 1 or mutations:
        raise ValueError('Dynamic or ambiguous __all__ requires explicit importer review: ' + source)
    exports = ast.literal_eval(declarations[0].value)
    if not isinstance(exports, (list, tuple)) or any(not isinstance(name, str) for name in exports) or len(exports) != len(set(exports)):
        raise ValueError('Invalid public export list: ' + source)
    return exports

def catalog(root=SNAPSHOT):
    lock = check(root)
    paths = json.loads((root / 'source-tree.json').read_text())
    lib = LIBRARY
    result = {'schema_version': 1, 'commit': lock['commit'],
              'interpretation': 'Discovery inventory, not accepted features or a support-rate denominator.',
              'official_test_files': [p for p in paths if p.startswith(lock['test_directory'] + '/') and Path(p).name.startswith('test') and p.endswith('.py')],
              'api_modules': [p for p in paths if p.startswith(lib + '/') and p.endswith('.py')],
              'tutorials_examples': [p for p in paths if p.startswith(('examples/', 'tutorials/', 'gallery/')) and p.endswith(('.py', '.sh', '.md', '.rst', '.ipynb'))]}
    result['public_exports'] = []
    for source in lock['catalog_inputs']:
        namespace = source.removesuffix('/__init__.py').replace('/', '.')
        tree = ast.parse((root/'catalog'/source).read_text())
        exports = export_names(tree, source)
        origins = {alias.asname or alias.name: node.module.replace('.', '/') + '.py'
                   for node in tree.body if isinstance(node, ast.ImportFrom) and node.module
                   for alias in node.names}
        for name in exports:
            if name.startswith('_'):
                continue  # __version__ is metadata, not an execution capability.
            implementation = origins.get(name)
            if implementation not in paths and implementation and implementation.removesuffix('.py')+'/__init__.py' in paths:
                implementation = implementation.removesuffix('.py')+'/__init__.py'
            result['public_exports'].append({'namespace': namespace, 'name': name, 'source': source,
                                            'implementation': implementation if implementation in paths else source})
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-catalog', action='store_true')
    args = parser.parse_args()
    check()
    expected = catalog()
    output = ROOT / 'support/upstream-catalog.json'
    if args.write_catalog:
        output.write_text(json.dumps(expected, indent=2) + '\n')
    elif not output.is_file() or json.loads(output.read_text()) != expected:
        raise ValueError('Stale catalog: run --write-catalog after reviewing the upstream lock')
    print('Upstream hashes and discovery catalog verified')
if __name__ == '__main__':
    main()
