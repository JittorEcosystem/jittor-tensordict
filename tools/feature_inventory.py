"""Pure user-facing capability discovery from pinned public exports and paths.

Entries are review candidates, never device or numerical acceptance. Public API
symbols, operation families, source modules and tutorial entry points can overlap.
No TensorDict, Torch or Jittor modules are imported to discover this inventory.
"""
import re

GROUP_TITLES = {
    'containers': {'zh':'容器与结构转换','en':'Containers and structure conversion'},
    'keys-and-indexing': {'zh':'键、索引与字段操作','en':'Keys, indexing and field operations'},
    'shape-and-batch': {'zh':'形状与批次操作','en':'Shape and batch operations'},
    'nested-and-tensorclass': {'zh':'嵌套数据与 tensorclass','en':'Nested data and tensorclass'},
    'tensor-operations': {'zh':'逐叶张量操作与数值工具','en':'Leaf tensor operations and numerical utilities'},
    'neural-network': {'zh':'神经网络模块与参数管理','en':'Neural-network modules and parameter management'},
    'probabilistic': {'zh':'概率模块与分布','en':'Probabilistic modules and distributions'},
    'storage-and-serialization': {'zh':'存储、memmap 与序列化','en':'Storage, memory mapping and serialization'},
    'distributed-and-device': {'zh':'设备与分布式传输','en':'Devices and distributed transport'},
    'transforms-and-compilation': {'zh':'函数变换、编译与图执行','en':'Function transforms, compilation and graphs'},
    'additional-api': {'zh':'其它公开 API 与新增模块入口','en':'Additional public APIs and new module entry points'},
    'official-guidance': {'zh':'官方教程与可选功能指南','en':'Official tutorials and optional-feature guidance'},
}

def slug(value):
    return re.sub(r'[^a-z0-9]+','-',value.lower()).strip('-')

# Names are exported from the two real __all__ declarations, not invented APIs.
# The mapping classifies them; unknown future exports still produce pending rows.
EXPORT_GROUPS = {
    'containers': 'TensorDict TensorDictBase LazyStackedTensorDict UnbatchedTensor from_dict from_any from_namedtuple from_struct_array from_tuple fromkeys make_tensordict from_pytree is_tensor_collection is_batchedtensor',
    'keys-and-indexing': 'NestedKey unravel_key unravel_key_list parse_tensor_dict_string get_defaults_to_none set_get_defaults_to_none',
    'shape-and-batch': 'stack cat lazy_stack maybe_dense_stack dense_stack_tds merge_tensordicts pad pad_sequence lazy_legacy set_lazy_legacy list_to_stack set_list_to_stack',
    'nested-and-tensorclass': 'TensorClass tensorclass from_dataclass MetaData NonTensorData NonTensorDataBase NonTensorStack is_non_tensor is_tensorclass default_is_leaf is_leaf_nontensor capture_non_tensor_stack set_capture_non_tensor_stack',
    'tensor-operations': 'assert_close assert_allclose_td',
    'neural-network': 'from_module from_modules as_tensordict_module TensorDictParams TensorDictModule TensorDictModuleBase TensorDictModuleWrapper WrapModule TensorDictSequential EnsembleModule make_functional get_functional is_functional repopulate_module dispatch skip_existing set_skip_existing',
    'probabilistic': 'ProbabilisticTensorDictModule ProbabilisticTensorDictSequential InteractionType set_interaction_type AddStateIndependentNormalScale CompositeDistribution NormalParamExtractor OneHotCategorical rand_one_hot TruncatedNormal add_custom_mapping biased_softplus inv_softplus mappings composite_lp_aggregate set_composite_lp_aggregate',
    'storage-and-serialization': 'MemoryMappedTensor PersistentTensorDict memmap load_memmap save load from_h5 from_consolidated',
    'transforms-and-compilation': 'CudaGraphModule',
}
PURPOSES = {
    'TensorDict':('具名张量批次容器','named tensor batch container'),
    'TensorDictBase':('容器公共接口','public container interface'),
    'LazyStackedTensorDict':('惰性堆叠容器','lazy stacked container'),
    'UnbatchedTensor':('非批次张量包装','unbatched tensor wrapper'),
    'NestedKey':('嵌套键类型','nested-key type'),
    'TensorClass':('类型化张量数据类','typed tensor data class'),
    'tensorclass':('张量数据类装饰器','tensor data-class decorator'),
    'TensorDictModule':('按输入/输出键包装模块','key-based module wrapper'),
    'TensorDictSequential':('按键串联模块','key-based module sequence'),
    'TensorDictParams':('参数与 buffer 容器','parameter and buffer container'),
    'MemoryMappedTensor':('磁盘映射张量','memory-mapped tensor'),
    'PersistentTensorDict':('持久化容器','persistent container'),
    'CudaGraphModule':('CUDA 图模块入口','CUDA graph module entry point'),
    'CompositeDistribution':('复合概率分布','composite probability distribution'),
    'ProbabilisticTensorDictModule':('概率采样模块','probabilistic sampling module'),
}


def discover(catalog, paths):
    paths=set(paths);records={}
    def add(identifier,group,zh,en,sources,category='source_entry',symbols=None):
        sources=sorted({p for p in sources if p in paths})
        if not sources:return
        if identifier in records:raise ValueError('Duplicate capability id: '+identifier)
        row=dict(id=identifier,group=group,category=category,description_zh=zh,description_en=en,sources=sources)
        if symbols:row['symbols']=symbols
        records[identifier]=row
    classifier={name:group for group,names in EXPORT_GROUPS.items() for name in names.split()}
    for exported in catalog['public_exports']:
        name=exported['name'];namespace=exported['namespace'];group=classifier.get(name,'additional-api')
        zh,en=PURPOSES.get(name,(GROUP_TITLES[group]['zh']+'公开接口',GROUP_TITLES[group]['en'].lower()+' public API'))
        full=namespace+'.'+name
        add('api-'+slug(namespace)+'-'+name,group,name+'：'+zh,name+': '+en,
            [exported['source'],exported['implementation']],'public_export',[full])

    operations=[
        ('field-selection','keys-and-indexing','字段选择、排除、重命名与更新','Field selection, exclusion, renaming and updates',['tensordict/base.py','tutorials/sphinx_tuto/tensordict_keys.py']),
        ('batch-indexing','keys-and-indexing','切片、布尔/高级索引及批次写入','Slicing, boolean/advanced indexing and batch assignment',['tensordict/_td.py','tutorials/sphinx_tuto/tensordict_slicing.py']),
        ('nested-keys','keys-and-indexing','嵌套键访问与键展开/还原','Nested-key access and key flattening/unflattening',['tensordict/_nestedkey.py','tensordict/base.py']),
        ('batch-shape','shape-and-batch','batch_size 与叶张量形状约束','Batch-size and leaf-shape constraints',['tensordict/base.py','tutorials/sphinx_tuto/tensordict_shapes.py']),
        ('reshape-view','shape-and-batch','reshape/view/flatten/unflatten','Reshape, view, flatten and unflatten',['tensordict/base.py']),
        ('axis-operations','shape-and-batch','permute/transpose/squeeze/unsqueeze/expand','Permute, transpose, squeeze, unsqueeze and expand',['tensordict/base.py']),
        ('batch-partition','shape-and-batch','split/chunk/unbind/gather','Split, chunk, unbind and gather',['tensordict/base.py']),
        ('nested-ragged','nested-and-tensorclass','嵌套与不等长叶数据、padding 转换','Nested/ragged leaves and padded conversion',['tensordict/base.py','tensordict/_lazy.py','test/test_tensordict.py']),
        ('tensorclass-behavior','nested-and-tensorclass','tensorclass 字段、索引与张量操作','Tensorclass fields, indexing and tensor operations',['tensordict/tensorclass.py','test/test_tensorclass.py']),
        ('leaf-apply','tensor-operations','逐叶 apply/map 与复制','Leaf-wise apply/map and cloning',['tensordict/base.py']),
        ('leaf-math-autograd','tensor-operations','逐叶算术、归约与梯度接口','Leaf arithmetic, reductions and gradient interfaces',['tensordict/_torch_func.py','tensordict/_reductions.py','test/test_tensordict.py']),
        ('device-conversion','distributed-and-device','设备/dtype 转换与 pinned memory','Device/dtype conversion and pinned memory',['tensordict/base.py','benchmarks/common/h2d_test.py']),
        ('shared-memory','distributed-and-device','共享内存与多进程数据交换','Shared memory and multiprocessing exchange',['tensordict/base.py','test/test_distributed.py']),
        ('distributed-communication','distributed-and-device','分布式 send/recv/gather 与异步传输','Distributed send/recv/gather and asynchronous transport',['tensordict/base.py','docs/source/distributed.rst','test/test_distributed.py']),
        ('consolidated-storage','storage-and-serialization','合并存储与重建','Consolidated storage and reconstruction',['tensordict/base.py','tensordict/_td.py']),
        ('serialization-pickle','storage-and-serialization','序列化及跨进程重建','Serialization and cross-process reconstruction',['tensordict/_reductions.py','test/test_tensordict.py']),
        ('hdf5-storage','storage-and-serialization','HDF5 持久化读写','HDF5 persistence',['tensordict/persistent.py','test/test_h5.py']),
        ('locking-preallocation','storage-and-serialization','结构锁定、原位更新与预分配','Structure locking, in-place updates and preallocation',['tensordict/base.py','tutorials/sphinx_tuto/tensordict_preallocation.py']),
        ('torch-compile','transforms-and-compilation','torch.compile 兼容入口','torch.compile integration entry points',['test/test_compile.py','benchmarks/compile/compile_td_test.py']),
        ('vmap-functional','transforms-and-compilation','vmap/functorch 与函数式模块','vmap/functorch and functional modules',['test/test_functorch.py','tensordict/nn/functional_modules.py']),
        ('fx-prototype','transforms-and-compilation','FX 图优化原型入口','Prototype FX graph optimization',['tensordict/prototype/fx.py','test/test_fx.py']),
        ('pytree-integration','transforms-and-compilation','PyTree 注册与结构转换','PyTree registration and structure conversion',['tensordict/_pytree.py','benchmarks/common/pytree_benchmarks_test.py']),
    ]
    for identifier,group,zh,en,sources in operations:add('operation-'+identifier,group,zh,en,sources)
    # Existing public implementation paths are represented by the API/operation
    # families. New modules still appear as explicit review candidates.
    represented={p for row in records.values() for p in row['sources']}
    descriptions={
        'tensordict/_contextlib.py':('容器上下文管理机制','Container context management'),
        'tensordict/_tensorcollection.py':('张量集合公共协议','Tensor collection protocol'),
        'tensordict/tensordict.py':('TensorDict 兼容导入入口','TensorDict compatibility import entry point'),
        'tensordict/nn/distributions/composite.py':('复合分布实现','Composite distribution implementation'),
        'tensordict/nn/distributions/truncated_normal.py':('截断正态分布实现','Truncated normal distribution implementation'),
        'tensordict/nn/distributions/utils.py':('概率分布参数变换工具','Distribution parameter transformation utilities'),
        'tensordict/nn/cudagraphs.py':('CUDA 图执行实现','CUDA graph execution implementation'),
        'tensordict/nn/ensemble.py':('模块 ensemble 实现','Module ensemble implementation'),
        'tensordict/nn/distributions/continuous.py':('连续概率分布模块','Continuous distribution module'),
        'tensordict/nn/distributions/discrete.py':('离散概率分布模块','Discrete distribution module'),
        'tensordict/_datasets.py':('数据集互操作入口','Dataset interoperability entry point'),
    }
    for path in sorted(paths):
        if not path.startswith('tensordict/') or not path.endswith('.py') or path in represented or path.endswith('/__init__.py'):
            continue
        stem=path.removeprefix('tensordict/').removesuffix('.py')
        zh,en=descriptions.get(path,(stem+' 模块入口候选',stem+' module entry-point candidate'))
        group='probabilistic' if path.startswith('tensordict/nn/distributions/') else 'neural-network' if path.startswith('tensordict/nn/') else 'additional-api'
        add('module-'+slug(stem),group,zh,en,[path],'module_entry')

    tutorial_titles={
        'data_fashion':('Fashion 数据加载','Fashion data loading'),
        'export':('模型导出示例','Model export example'),
        'streamed_tensordict':('流式 TensorDict 示例','Streaming TensorDict example'),
        'tensorclass_fashion':('tensorclass Fashion 示例','Tensorclass Fashion example'),
        'tensorclass_imagenet':('tensorclass ImageNet 示例','Tensorclass ImageNet example'),
        'tensordict_keys':('键与嵌套结构','Keys and nested structures'),
        'tensordict_memory':('内存管理','Memory management'),
        'tensordict_module':('键驱动神经网络','Key-driven neural networks'),
        'tensordict_preallocation':('预分配与原位数据写入','Preallocation and in-place writes'),
        'tensordict_shapes':('shape 与 batch 语义','Shape and batch semantics'),
        'tensordict_slicing':('切片与索引','Slicing and indexing'),
        'distributed':('分布式传输','Distributed transport'),
        'saving':('保存与读取','Saving and loading'),
        'fx':('FX 原型','FX prototype'),
        'overview':('容器操作概览','Container operation overview'),
        'td':('容器参考 API','Container reference API'),
        'tc':('tensorclass 参考 API','Tensorclass reference API'),
        'nn':('神经网络参考 API','Neural-network reference API'),
    }
    for path in sorted(paths):
        tutorial=path.startswith(('tutorials/sphinx_tuto/','gallery/')) and path.endswith(('.py','.ipynb'))
        document=path.startswith('docs/source/') and path.endswith(('.rst','.md')) and '/_' not in path and '/generated/' not in path
        stem=path.rsplit('/',1)[-1].rsplit('.',1)[0]
        if not (tutorial or document) or stem in ('index','README'):continue
        zh,en=tutorial_titles.get(stem,(stem.replace('_',' '),stem.replace('_',' ')))
        add('guide-'+slug(path.rsplit('.',1)[0]),'official-guidance',zh+'（官方指南/示例）',en+' (official guide/example)',[path],'optional_guidance')
    return sorted(records.values(),key=lambda row:(row['group'],row['id']))
