"""Task priorities are editorial, shared by both languages and both pages."""
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import validation_report as vr
import support_matrix as sm


def test_task_priority_controls_both_languages_and_pages(monkeypatch, tmp_path):
    scope = json.loads((ROOT / 'support/scope.json').read_text())
    names = json.loads((ROOT / 'support/tasks.json').read_text())
    lock = json.loads((ROOT / 'upstream/lock.json').read_text())
    original = vr.make_tasks(scope, lock, names, sm.example_groups)
    reordered = vr.make_tasks(scope, lock, dict(reversed(list(names.items()))), sm.example_groups)
    ids = [task['id'] for task in original]
    assert ids[0] == 'unit-tests'
    assert ids[1:] == [key for key in names if key in ids]
    assert [task['id'] for task in reordered] == ['unit-tests', *reversed(ids[1:])]
    for suffix in ('', '.en'):
        support = (ROOT / ('docs/support' + suffix + '.md')).read_text()
        validation = (ROOT / ('docs/validation' + suffix + '.md')).read_text()
        rows = [line for line in support.splitlines() if line.startswith('| [')]
        assert len(rows) == len(ids)
        for row, key in zip(rows, ids):
            assert '(validation' + suffix + '.md#' + vr.anchor(key) + ')' in row
        positions = [validation.index('<a id="' + vr.anchor(key) + '"></a>') for key in ids]
        assert positions == sorted(positions)


def test_complete_tutorial_inventory_and_scenario_priority():
    from upstream_inventory import catalog
    names = json.loads((ROOT / 'support/tasks.json').read_text())
    source_tree = json.loads((ROOT / 'upstream/snapshot/source-tree.json').read_text())
    expected = {path for path in source_tree if path.startswith('tutorials/sphinx_tuto/') and path.endswith('.py')}
    assert set(names) == expected == set(catalog()['runnable_examples'])
    scope = json.loads((ROOT / 'support/scope.json').read_text())
    groups = sm.example_groups([row for row in scope['upstream_features'] if row['group'] == 'examples'])
    assert {group['target'] for group in groups} == expected
    order = list(names)
    prefix = 'tutorials/sphinx_tuto/'
    assert order.index(prefix+'tensordict_memory.py') < order.index(prefix+'data_fashion.py')
    assert order.index(prefix+'tensorclass_fashion.py') < order.index(prefix+'tensorclass_imagenet.py')
