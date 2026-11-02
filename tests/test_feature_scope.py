"""Official TensorDict breadth remains visible without granting device support."""
import copy
import json
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import feature_inventory
import support_matrix

def inputs():
    return (json.loads((ROOT/'support/upstream-catalog.json').read_text()),
            json.loads((ROOT/'upstream/snapshot/source-tree.json').read_text()))

def test_discovery_has_unique_source_backed_bilingual_rows():
    catalog,paths=inputs();rows=feature_inventory.discover(catalog,paths)
    assert len({row['id'] for row in rows})==len(rows)
    assert all(row['sources'] and set(row['sources'])<=set(paths) for row in rows)
    assert all(row['description_zh'] and row['description_en'] and row['group'] in feature_inventory.GROUP_TITLES for row in rows)
    assert set(feature_inventory.GROUP_TITLES)<=set(row['group'] for row in rows)
    discovered={symbol for row in rows for symbol in row.get('symbols',[])}
    assert discovered=={entry['namespace']+'.'+entry['name'] for entry in catalog['public_exports']}
    assert 'tensordict.TensorClass' in discovered and 'tensordict.tensorclass' in discovered

def test_new_export_creates_pending_row():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    changed=copy.deepcopy(catalog);changed['public_exports'].append(dict(namespace='tensordict',name='FutureAPI',source='tensordict/__init__.py',implementation='tensordict/base.py'))
    refreshed=support_matrix.refresh_features(scope,changed,paths)
    new=[row for row in refreshed['upstream_features'] if row['id'] not in {old['id'] for old in scope['upstream_features']}]
    assert len(new)==1 and set(new[0]['backends'].values())=={'unverified'}
    assert new[0]['test_nodes']==[] and new[0]['runtime_evidence']=={}

@pytest.mark.parametrize('source',['tensordict/future_module.py','tensordict/nn/future_network.py','docs/source/future_feature.rst','tutorials/sphinx_tuto/future_example.py'])
def test_new_official_entry_is_not_silently_omitted(source):
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    refreshed=support_matrix.refresh_features(scope,catalog,paths+[source])
    added=[row for row in refreshed['upstream_features'] if source in row['sources']]
    assert added and all(set(row['backends'].values())=={'unverified'} for row in added)

def test_refresh_preserves_evidence_without_mutating_input():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    row=scope['upstream_features'][0];row['backends']['cuda']='partial';row['runtime_evidence']['cuda']='reviewed-run';row['test_nodes']=['test/example.py::test'];row['limitations']='Only measured shapes.'
    before=copy.deepcopy(scope);refreshed=support_matrix.refresh_features(scope,catalog,paths)
    assert scope==before and refreshed==scope

def test_removed_feature_requires_explicit_review():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    scope['upstream_features'].append({'id':'no-longer-official'})
    with pytest.raises(ValueError,match='disappeared'):support_matrix.refresh_features(scope,catalog,paths)

def test_duplicate_feature_id_rejected():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    scope['upstream_features'].append(copy.deepcopy(scope['upstream_features'][0]))
    with pytest.raises(ValueError,match='Duplicate'):support_matrix.refresh_features(scope,catalog,paths)

def test_official_feature_uses_same_runtime_evidence_gate():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    scope['upstream_features'][0]['backends']['cuda']='supported'
    with pytest.raises(ValueError,match='Host evidence'):support_matrix.validate(scope,{'runtime_runs':{}},{})

def test_each_official_feature_and_limit_is_visible_in_both_languages():
    scope=json.loads((ROOT/'support/scope.json').read_text());results=json.loads((ROOT/'support/results.json').read_text())
    row=scope['upstream_features'][0];row['backends']['cuda']='unsupported';row['limitations']='Only a specified dtype; no broad claim.'
    for english in (False,True):
        text=support_matrix.render(scope,results,english)
        for feature in scope['upstream_features']:assert feature['sources'][0] in text
        assert row['limitations'] in text
        assert text.index('### Adapter')<text.index('## Official capability' if english else '## 官方能力')

def test_missing_official_row_fails_check_mode(tmp_path,monkeypatch):
    scope=json.loads((ROOT/'support/scope.json').read_text());scope['upstream_features'].pop()
    (tmp_path/'support').mkdir()
    (tmp_path/'support/scope.json').write_text(json.dumps(scope))
    for name in ('results.json',):
        (tmp_path/'support'/name).write_text((ROOT/'support'/name).read_text())
    (tmp_path/'compatibility.json').write_text((ROOT/'compatibility.json').read_text())
    monkeypatch.setattr(support_matrix,'ROOT',tmp_path)
    monkeypatch.setattr(sys,'argv',['support_matrix.py'])
    with pytest.raises(ValueError,match='missing or stale'):support_matrix.main()


@pytest.mark.parametrize('source',["__all__ = ['a']\n__all__ += ['b']", "__all__ = ['a']\n__all__.append('b')"])
def test_dynamic_public_exports_require_explicit_review(source):
    import ast
    from upstream_inventory import export_names
    with pytest.raises(ValueError,match='explicit importer review'):
        export_names(ast.parse(source),'synthetic.py')


@pytest.mark.parametrize('field',['sources','discovery_ids','symbols'])
def test_accepted_source_change_requires_explicit_review(field):
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    row=next(row for row in scope['upstream_features'] if row.get('symbols'))
    row['backends']['cpu']='supported'
    row[field]=['different previously reviewed identity']
    with pytest.raises(ValueError,match='Accepted feature provenance changed'):
        support_matrix.refresh_features(scope,catalog,paths)

def test_unverified_metadata_can_refresh_without_promotion():
    catalog,paths=inputs();scope=support_matrix.refresh_features({'cases':[]},catalog,paths)
    scope['upstream_features'][0]['sources']=['previous-source']
    refreshed=support_matrix.refresh_features(scope,catalog,paths)
    assert refreshed['upstream_features'][0]['sources']!=['previous-source']
    assert set(refreshed['upstream_features'][0]['backends'].values())=={'unverified'}
