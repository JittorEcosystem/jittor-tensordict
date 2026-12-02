# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

按任务查看选定配置、执行结果及未覆盖范围。

验收规则见[测试说明](testing.md#acceptance-criteria)，更新方式见[维护约定](../support/README.md#validation-template)。

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | snapshot/test/test_nn.py::TestInteractionType::test_base, snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type0], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type1], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type2], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type3], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type4], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_raise[foo], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Bernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Beta], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Binomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Categorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Cauchy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Chi2], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[ContinuousBernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Dirichlet], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Exponential], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[FisherSnedecor], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Gamma], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Geometric], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Gumbel], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[HalfCauchy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[HalfNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[InverseGamma], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Kumaraswamy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LKJCholesky], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Laplace], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LogNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LogisticNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LowRankMultivariateNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[MixtureSameFamily], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Multinomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[MultivariateNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[NegativeBinomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Normal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[OneHotCategorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[OneHotCategoricalStraightThrough], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Pareto], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Poisson], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[RelaxedBernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[RelaxedOneHotCategorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[StudentT], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Uniform], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[VonMises], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Weibull], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Wishart], snapshot/test/test_nn.py::TestTDModule::test_module_method_and_kwargs, snapshot/test/test_nn.py::TestTDModule::test_mutable_sequence, snapshot/test/test_nn.py::TestTDModule::test_auto_unravel, snapshot/test/test_nn.py::TestTDModule::test_input_keys[True], snapshot/test/test_nn.py::TestTDModule::test_input_keys[False], snapshot/test/test_nn.py::TestTDModule::test_unused_out_to_in_map, snapshot/test/test_nn.py::TestTDModule::test_input_keys_dict_reversed, snapshot/test/test_nn.py::TestTDModule::test_input_keys_match_reversed, snapshot/test/test_nn.py::TestTDModule::test_input_keys_wrong_mapping[True], snapshot/test/test_nn.py::TestTDModule::test_input_keys_wrong_mapping[False], snapshot/test/test_nn.py::TestTDModule::test_reset, snapshot/test/test_nn.py::TestTDModule::test_reset_warning, snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net0], snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net1], snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net2], snapshot/test/test_nn.py::TestTDModule::test_reset_functional_called_once, snapshot/test/test_nn.py::TestTDModule::test_reset_extra_dims, snapshot/test/test_nn.py::TestTDModule::test_stateful[True], snapshot/test/test_nn.py::TestTDModule::test_stateful[False], snapshot/test/test_nn.py::TestTDModule::test_stateful_tensorclass[True], snapshot/test/test_nn.py::TestTDModule::test_stateful_tensorclass[False], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_strict[True], snapshot/test/test_nn.py::TestTDModule::test_strict[False], snapshot/test/test_nn.py::TestTDModule::test_nontensor, snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_dispatch_deactivate, snapshot/test/test_nn.py::TestTDModule::test_dispatch, snapshot/test/test_nn.py::TestTDModule::test_dispatch_changing_size, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_confusing, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_args, snapshot/test/test_nn.py::TestTDModule::test_dispatch_auto_batch_size[True], snapshot/test/test_nn.py::TestTDModule::test_dispatch_auto_batch_size[False], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_extra_args, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_sep, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_source[keys_in], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_source[source1], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_dest[other], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_dest[dest1], snapshot/test/test_nn.py::TestTDModule::test_dispatch_multi, snapshot/test/test_nn.py::TestTDModule::test_dispatch_module_with_additional_parameters, snapshot/test/test_nn.py::TestTDModule::test_tdmodule_dict_output[dict], snapshot/test/test_nn.py::TestTDModule::test_tdmodule_dict_output[TensorDict], snapshot/test/test_nn.py::TestTDModule::test_tdmodule_inplace, snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-True], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-None], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-True], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-None], snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict, snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict_select_subsequence, snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict_select_outkeys, snapshot/test/test_nn.py::TestTDSequence::test_input_keys[True], snapshot/test/test_nn.py::TestTDSequence::test_input_keys[False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_tdoutput, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion_constructor, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion_constructor_exec, snapshot/test/test_nn.py::TestTDSequence::test_stateful[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful[False], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic_deprec[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic_deprec[False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_intermediate_dist, snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic[False], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_subsequence_weight_update, snapshot/test/test_nn.py::TestSIM::test_cm[random], snapshot/test/test_nn.py::TestSIM::test_cm[mode], snapshot/test/test_nn.py::TestSIM::test_dec[random], snapshot/test/test_nn.py::TestSIM::test_dec[mode], snapshot/test/test_nn.py::test_keyerr_msg, snapshot/test/test_nn.py::test_input, snapshot/test/test_nn.py::test_method_forward, snapshot/test/test_nn.py::TestSkipExisting::test_global[True], snapshot/test/test_nn.py::TestSkipExisting::test_global[False], snapshot/test/test_nn.py::TestSkipExisting::test_global[None], snapshot/test/test_nn.py::TestSkipExisting::test_global_with_module, snapshot/test/test_nn.py::TestSkipExisting::test_module, snapshot/test/test_nn.py::TestSkipExisting::test_tdmodule, snapshot/test/test_nn.py::TestSkipExisting::test_tdseq, snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key2], snapshot/test/test_nn.py::test_serialization[True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[2-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[2-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[None-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[None-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[num_samples2-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[num_samples2-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[False-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[False-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_intermediate_probabilistic_seq_n_samples[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_intermediate_probabilistic_seq_n_samples[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[sample_log_prob], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[log_prob_key2], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[log_prob_key3], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[sample_log_prob], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[log_prob_key2], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[log_prob_key3], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_index_prob_seq, snapshot/test/test_nn.py::TestEnsembleModule::test_init, snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net0], snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net1], snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net2], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net0], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net1], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net2], snapshot/test/test_nn.py::TestEnsembleModule::test_reset_once, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params, snapshot/test/test_nn.py::TestTensorDictParams::test_constructors, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_cast, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_tying, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_post_hook, snapshot/test/test_nn.py::TestTensorDictParams::test_tdparams_clone, snapshot/test/test_nn.py::TestTensorDictParams::test_tdparams_clone_tying, snapshot/test/test_nn.py::TestTensorDictParams::test_func_on_tdparams[False], snapshot/test/test_nn.py::TestTensorDictParams::test_func_on_tdparams[True], snapshot/test/test_nn.py::TestTensorDictParams::test_inplace_ops, snapshot/test/test_nn.py::TestCompositeDist::test_const, snapshot/test/test_nn.py::TestCompositeDist::test_sample, snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate, snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[None], snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[True], snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[False], snapshot/test/test_nn.py::TestCompositeDist::test_from_distributions, snapshot/test/test_nn.py::TestCompositeDist::test_sample_named, snapshot/test/test_nn.py::TestCompositeDist::test_rsample, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_composite_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_composite, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_composite_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_composite, snapshot/test/test_nn.py::TestCompositeDist::test_cdf, snapshot/test/test_nn.py::TestCompositeDist::test_icdf, snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested_legacy[mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested_legacy[mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested[mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested[mean], snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_basic, snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_sequence, snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_init_value, snapshot/test/test_nn.py::TestStateDict::test_sd_params[True], snapshot/test/test_nn.py::TestStateDict::test_sd_params[False], snapshot/test/test_nn.py::TestToModule::test_static[True-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_static[True-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_static[True-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_static[True-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_static[False-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_static[False-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_static[False-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[True-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[True-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[True-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[True-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[False-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[False-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[False-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[False-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_params_detach[True], snapshot/test/test_nn.py::TestToModule::test_params_detach[False], snapshot/test/test_nn.py::TestAsTDM::test_module[d-c], snapshot/test/test_nn.py::TestAsTDM::test_module[d-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_module[out_keys1-c], snapshot/test/test_nn.py::TestAsTDM::test_module[out_keys1-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_free_func[d-c], snapshot/test/test_nn.py::TestAsTDM::test_free_func[d-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_free_func[out_keys1-c], snapshot/test/test_nn.py::TestAsTDM::test_free_func[out_keys1-in_keys1]; x86_64 / x86_64 | 部分验证 | [Jittor — test nn cpu jittor](#execution-test-nn-cpu-jittor) | Verified on Jittor/compat 062d595e (475 collected, 0 collection errors; full file: 465 passed, 8 failed, 2 skipped, zero fallback on both x86_64 CPU and RTX 4090 CUDA); all 465 passing nodes (100% of TestInteractionType 45/45, TestSelectOutKeys 60/60, TestCompositeDist 55/55, TestEnsembleModule 8/8, TestAsTDM 8/8, TestSkipExisting 7/7, TestSIM 4/4, TestAddStateIndependentNormalScale 3/3; TestToModule 21/22 including nn.Transformer and test_cm_meta; TestTDModule 109/112 including test_reset_functional 3/3; TestTDSequence 102/103) are recorded and matched against native PyTorch CPU and CUDA oracles. Remaining 8 failures: TensorDictModule pickle/deepcopy __setstate__ (2: test_deepcopy, test_serialization[False]), Module.state_dict __batch_size post-hook (2: TestTensorDictParams::test_load_state_dict, TestStateDict::test_sd_module), Module._apply on TensorDict buffer (1: test_module_buffer), CompositeDistribution deterministic_sample warning (1: test_no_warning_single_key), shared parameter identity after to_module(inplace=False) (1: TestToModule::test_static[False-_module_shared-_x-False]), and missing standalone functorch vmap (1: test_vmap_kwargs); 2 functorch tests skipped. |
| CPU | snapshot/test/test_tensordict.py::TestGeneric::test_depth, snapshot/test/test_tensordict.py::TestGeneric::test_cat_td[device0], snapshot/test/test_tensordict.py::TestGeneric::test_cat_from_tensordict, snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[True], snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[False], snapshot/test/test_tensordict.py::TestGeneric::test_construct_from_kwargs, snapshot/test/test_tensordict.py::TestGeneric::test_dtype, snapshot/test/test_tensordict.py::TestGeneric::test_empty, snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[True], snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[False], snapshot/test/test_tensordict.py::TestGeneric::test_expand[device0], snapshot/test/test_tensordict.py::TestGeneric::test_expand_as, snapshot/test/test_tensordict.py::TestGeneric::test_expand_with_singleton[device0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out1], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out2], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out3], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out4], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_00, snapshot/test/test_tensordict.py::TestGeneric::test_fromkeys, snapshot/test/test_tensordict.py::TestGeneric::test_from_any, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_list, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_userdict, snapshot/test/test_tensordict.py::TestGeneric::test_from_dataclass, snapshot/test/test_tensordict.py::TestGeneric::test_from_dict_instance, snapshot/test/test_tensordict.py::TestGeneric::test_getitem_nested, snapshot/test/test_tensordict.py::TestGeneric::test_inferred_view_size, snapshot/test/test_tensordict.py::TestGeneric::test_is_empty, snapshot/test/test_tensordict.py::TestGeneric::test_is_in, snapshot/test/test_tensordict.py::TestGeneric::test_keys_view, snapshot/test/test_tensordict.py::TestGeneric::test_mask_td[device0], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td_reset_bs]; x86_64 / x86_64 | 部分验证 | [Jittor — test tensordict cpu jittor](#execution-test-tensordict-cpu-jittor) | Unblocked at collection on Jittor/compat 062d595e (12,180 nodes collected); 46 shared CPU/CUDA nodes pass on CPU (46/46) and 66 nodes pass on RTX 4090 CUDA (66/66 including test_create_on_device and 19 explicit cuda:0 device1 nodes across TestGeneric and TestTensorDictsRequiresGrad); remaining test_tensordict.py nodes are not scored. |
| CPU | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; x86_64 / x86_64 | 部分验证 | [Jittor — test utils cpu jittor](#execution-test-utils-cpu-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 062d595e; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 062d595e. |
| NVIDIA / CUDA | snapshot/test/test_functorch.py::TestPyTree::test_pytree_map, snapshot/test/test_functorch.py::TestPyTree::test_pytree_map_batch, snapshot/test/test_functorch.py::TestPyTree::test_pytree_vs_apply, snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest0], snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest1], snapshot/test/test_functorch.py::TestPyTree::test_shape_map; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test functorch cuda jittor](#execution-test-functorch-cuda-jittor) | RTX 4090 CUDA selection covers 6 official TestPyTree nodes (including explicit cuda:0 test_device_map[dest1]) on Jittor/compat 062d595e; vmap/functorch transform nodes are not scored. |
| NVIDIA / CUDA | test/test_memmap.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection on Jittor/compat 062d595e: jittor.compat.torch lacks StorageBase (used by MemoryMappedTensor). |
| NVIDIA / CUDA | snapshot/test/test_nn.py::TestInteractionType::test_base, snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type0], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type1], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type2], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type3], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_conversion[str_and_expected_type4], snapshot/test/test_nn.py::TestInteractionType::test_from_str_correct_raise[foo], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Bernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Beta], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Binomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Categorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Cauchy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Chi2], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[ContinuousBernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Dirichlet], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Exponential], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[FisherSnedecor], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Gamma], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Geometric], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Gumbel], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[HalfCauchy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[HalfNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[InverseGamma], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Kumaraswamy], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LKJCholesky], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Laplace], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LogNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LogisticNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[LowRankMultivariateNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[MixtureSameFamily], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Multinomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[MultivariateNormal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[NegativeBinomial], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Normal], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[OneHotCategorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[OneHotCategoricalStraightThrough], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Pareto], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Poisson], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[RelaxedBernoulli], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[RelaxedOneHotCategorical], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[StudentT], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Uniform], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[VonMises], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Weibull], snapshot/test/test_nn.py::TestInteractionType::test_deterministic_sample[Wishart], snapshot/test/test_nn.py::TestTDModule::test_module_method_and_kwargs, snapshot/test/test_nn.py::TestTDModule::test_mutable_sequence, snapshot/test/test_nn.py::TestTDModule::test_auto_unravel, snapshot/test/test_nn.py::TestTDModule::test_input_keys[True], snapshot/test/test_nn.py::TestTDModule::test_input_keys[False], snapshot/test/test_nn.py::TestTDModule::test_unused_out_to_in_map, snapshot/test/test_nn.py::TestTDModule::test_input_keys_dict_reversed, snapshot/test/test_nn.py::TestTDModule::test_input_keys_match_reversed, snapshot/test/test_nn.py::TestTDModule::test_input_keys_wrong_mapping[True], snapshot/test/test_nn.py::TestTDModule::test_input_keys_wrong_mapping[False], snapshot/test/test_nn.py::TestTDModule::test_reset, snapshot/test/test_nn.py::TestTDModule::test_reset_warning, snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net0], snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net1], snapshot/test/test_nn.py::TestTDModule::test_reset_functional[net2], snapshot/test/test_nn.py::TestTDModule::test_reset_functional_called_once, snapshot/test/test_nn.py::TestTDModule::test_reset_extra_dims, snapshot/test/test_nn.py::TestTDModule::test_stateful[True], snapshot/test/test_nn.py::TestTDModule::test_stateful[False], snapshot/test/test_nn.py::TestTDModule::test_stateful_tensorclass[True], snapshot/test/test_nn.py::TestTDModule::test_stateful_tensorclass[False], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[mode-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[random-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_deprec[None-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[mode-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[random-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-1.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic_kwargs[None-2.0-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_strict[True], snapshot/test/test_nn.py::TestTDModule::test_strict[False], snapshot/test/test_nn.py::TestTDModule::test_nontensor, snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[mode-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[random-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-True-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys0], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys1], snapshot/test/test_nn.py::TestTDModule::test_stateful_probabilistic[None-False-out_keys2], snapshot/test/test_nn.py::TestTDModule::test_dispatch_deactivate, snapshot/test/test_nn.py::TestTDModule::test_dispatch, snapshot/test/test_nn.py::TestTDModule::test_dispatch_changing_size, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_confusing, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_args, snapshot/test/test_nn.py::TestTDModule::test_dispatch_auto_batch_size[True], snapshot/test/test_nn.py::TestTDModule::test_dispatch_auto_batch_size[False], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_extra_args, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_sep, snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_source[keys_in], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_source[source1], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_dest[other], snapshot/test/test_nn.py::TestTDModule::test_dispatch_nested_dest[dest1], snapshot/test/test_nn.py::TestTDModule::test_dispatch_multi, snapshot/test/test_nn.py::TestTDModule::test_dispatch_module_with_additional_parameters, snapshot/test/test_nn.py::TestTDModule::test_tdmodule_dict_output[dict], snapshot/test/test_nn.py::TestTDModule::test_tdmodule_dict_output[TensorDict], snapshot/test/test_nn.py::TestTDModule::test_tdmodule_inplace, snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-True], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[True-None], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-True], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_inplace[False-None], snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict, snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict_select_subsequence, snapshot/test/test_nn.py::TestTDSequence::test_ordered_dict_select_outkeys, snapshot/test/test_nn.py::TestTDSequence::test_input_keys[True], snapshot/test/test_nn.py::TestTDSequence::test_input_keys[False], snapshot/test/test_nn.py::TestTDSequence::test_tdseq_tdoutput, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion_constructor, snapshot/test/test_nn.py::TestTDSequence::test_key_exclusion_constructor_exec, snapshot/test/test_nn.py::TestTDSequence::test_stateful[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful[False], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic_deprec[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic_deprec[False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq[False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[None-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[False-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-None-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-False-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-None], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-False], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_multdist[True-True-True], snapshot/test/test_nn.py::TestTDSequence::test_probtdseq_intermediate_dist, snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic[True], snapshot/test/test_nn.py::TestTDSequence::test_stateful_probabilistic[False], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[None-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys1-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys2-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys3-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys4-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys5-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys6-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-None], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys1], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys2], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys3], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys4], snapshot/test/test_nn.py::TestTDSequence::test_submodule_sequence_nested[out_keys7-in_keys5], snapshot/test/test_nn.py::TestTDSequence::test_subsequence_weight_update, snapshot/test/test_nn.py::TestSIM::test_cm[random], snapshot/test/test_nn.py::TestSIM::test_cm[mode], snapshot/test/test_nn.py::TestSIM::test_dec[random], snapshot/test/test_nn.py::TestSIM::test_dec[mode], snapshot/test/test_nn.py::test_keyerr_msg, snapshot/test/test_nn.py::test_input, snapshot/test/test_nn.py::test_method_forward, snapshot/test/test_nn.py::TestSkipExisting::test_global[True], snapshot/test/test_nn.py::TestSkipExisting::test_global[False], snapshot/test/test_nn.py::TestSkipExisting::test_global[None], snapshot/test/test_nn.py::TestSkipExisting::test_global_with_module, snapshot/test/test_nn.py::TestSkipExisting::test_module, snapshot/test/test_nn.py::TestSkipExisting::test_tdmodule, snapshot/test/test_nn.py::TestSkipExisting::test_tdseq, snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_kwargs[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_dispatch_firstcall[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdseq_dispatch[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[True-False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdbase[False-False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap[False-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[True-out_d_key2], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key0], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key1], snapshot/test/test_nn.py::TestSelectOutKeys::test_tdmodule_wrap_dispatch[False-out_d_key2], snapshot/test/test_nn.py::test_serialization[True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[True-None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_tdprobseq_inplace[False-None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[2-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[2-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[None-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[None-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[num_samples2-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_n_samples[num_samples2-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[False-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_probabilistic_seq_n_samples[False-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_intermediate_probabilistic_seq_n_samples[True-True], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_intermediate_probabilistic_seq_n_samples[True-False], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[sample_log_prob], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[log_prob_key2], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_delta[log_prob_key3], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[None], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[sample_log_prob], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[log_prob_key2], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_nested_keys_probabilistic_normal[log_prob_key3], snapshot/test/test_nn.py::TestProbabilisticTensorDictModule::test_index_prob_seq, snapshot/test/test_nn.py::TestEnsembleModule::test_init, snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net0], snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net1], snapshot/test/test_nn.py::TestEnsembleModule::test_siso_forward[net2], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net0], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net1], snapshot/test/test_nn.py::TestEnsembleModule::test_chained_ensembles[net2], snapshot/test/test_nn.py::TestEnsembleModule::test_reset_once, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params, snapshot/test/test_nn.py::TestTensorDictParams::test_constructors, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_cast, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_tying, snapshot/test/test_nn.py::TestTensorDictParams::test_td_params_post_hook, snapshot/test/test_nn.py::TestTensorDictParams::test_tdparams_clone, snapshot/test/test_nn.py::TestTensorDictParams::test_tdparams_clone_tying, snapshot/test/test_nn.py::TestTensorDictParams::test_func_on_tdparams[False], snapshot/test/test_nn.py::TestTensorDictParams::test_func_on_tdparams[True], snapshot/test/test_nn.py::TestTensorDictParams::test_inplace_ops, snapshot/test/test_nn.py::TestCompositeDist::test_const, snapshot/test/test_nn.py::TestCompositeDist::test_sample, snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate, snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[None], snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[True], snapshot/test/test_nn.py::TestCompositeDist::test_set_composite_lp_aggregate_build_and_get[False], snapshot/test/test_nn.py::TestCompositeDist::test_from_distributions, snapshot/test/test_nn.py::TestCompositeDist::test_sample_named, snapshot/test/test_nn.py::TestCompositeDist::test_rsample, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_composite_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_log_prob_composite, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_composite_legacy, snapshot/test/test_nn.py::TestCompositeDist::test_entropy_composite, snapshot/test/test_nn.py::TestCompositeDist::test_cdf, snapshot/test/test_nn.py::TestCompositeDist::test_icdf, snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_legacy[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested_legacy[False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_nested[False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[True-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-True-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-True-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-False-mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_legacy[False-False-mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested_legacy[mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested_legacy[mean], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested[mode], snapshot/test/test_nn.py::TestCompositeDist::test_prob_module_seq_nested[mean], snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_basic, snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_sequence, snapshot/test/test_nn.py::TestAddStateIndependentNormalScale::test_add_scale_init_value, snapshot/test/test_nn.py::TestStateDict::test_sd_params[True], snapshot/test/test_nn.py::TestStateDict::test_sd_params[False], snapshot/test/test_nn.py::TestToModule::test_static[True-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_static[True-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_static[True-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_static[True-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_static[False-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_static[False-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_static[False-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[True-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[True-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[True-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[True-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[False-_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[False-_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm[False-_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm[False-_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_module_shared-_x-True], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_module_shared-_x-False], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_transformer-_tuple_x-True], snapshot/test/test_nn.py::TestToModule::test_cm_meta[_transformer-_tuple_x-False], snapshot/test/test_nn.py::TestToModule::test_params_detach[True], snapshot/test/test_nn.py::TestToModule::test_params_detach[False], snapshot/test/test_nn.py::TestAsTDM::test_module[d-c], snapshot/test/test_nn.py::TestAsTDM::test_module[d-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_module[out_keys1-c], snapshot/test/test_nn.py::TestAsTDM::test_module[out_keys1-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_free_func[d-c], snapshot/test/test_nn.py::TestAsTDM::test_free_func[d-in_keys1], snapshot/test/test_nn.py::TestAsTDM::test_free_func[out_keys1-c], snapshot/test/test_nn.py::TestAsTDM::test_free_func[out_keys1-in_keys1]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test nn cuda jittor](#execution-test-nn-cuda-jittor) | Verified on Jittor/compat 062d595e (475 collected, 0 collection errors; full file: 465 passed, 8 failed, 2 skipped, zero fallback on both x86_64 CPU and RTX 4090 CUDA); all 465 passing nodes (100% of TestInteractionType 45/45, TestSelectOutKeys 60/60, TestCompositeDist 55/55, TestEnsembleModule 8/8, TestAsTDM 8/8, TestSkipExisting 7/7, TestSIM 4/4, TestAddStateIndependentNormalScale 3/3; TestToModule 21/22 including nn.Transformer and test_cm_meta; TestTDModule 109/112 including test_reset_functional 3/3; TestTDSequence 102/103) are recorded and matched against native PyTorch CPU and CUDA oracles. Remaining 8 failures: TensorDictModule pickle/deepcopy __setstate__ (2: test_deepcopy, test_serialization[False]), Module.state_dict __batch_size post-hook (2: TestTensorDictParams::test_load_state_dict, TestStateDict::test_sd_module), Module._apply on TensorDict buffer (1: test_module_buffer), CompositeDistribution deterministic_sample warning (1: test_no_warning_single_key), shared parameter identity after to_module(inplace=False) (1: TestToModule::test_static[False-_module_shared-_x-False]), and missing standalone functorch vmap (1: test_vmap_kwargs); 2 functorch tests skipped. |
| NVIDIA / CUDA | snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device0], snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device1], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[True], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_reshape, snapshot/test/test_tensorclass.py::TestTensorClass::test_permute, snapshot/test/test_tensorclass.py::TestTensorClass::test_squeeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_unsqueeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_view, snapshot/test/test_tensorclass.py::TestTensorClass::test_unbind, snapshot/test/test_tensorclass.py::TestTensorClass::test_select, snapshot/test/test_tensorclass.py::TestTensorClass::test_consolidate[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_to_tensordict, snapshot/test/test_tensorclass.py::TestTensorClass::test_to_lazystack, snapshot/test/test_tensorclass.py::TestTensorClass::test_pre_allocate, snapshot/test/test_tensorclass.py::TestTensorClass::test_nested; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test tensorclass cuda jittor](#execution-test-tensorclass-cuda-jittor) | RTX 4090 CUDA selection covers 16 official tensorclass nodes (including explicit cuda:0 test_device[device1]) on Jittor/compat 062d595e; the remaining test_tensorclass.py nodes are not scored. |
| NVIDIA / CUDA | snapshot/test/test_tensordict.py::TestGeneric::test_depth, snapshot/test/test_tensordict.py::TestGeneric::test_cat_td[device0], snapshot/test/test_tensordict.py::TestGeneric::test_cat_from_tensordict, snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[True], snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[False], snapshot/test/test_tensordict.py::TestGeneric::test_construct_from_kwargs, snapshot/test/test_tensordict.py::TestGeneric::test_dtype, snapshot/test/test_tensordict.py::TestGeneric::test_empty, snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[True], snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[False], snapshot/test/test_tensordict.py::TestGeneric::test_expand[device0], snapshot/test/test_tensordict.py::TestGeneric::test_expand_as, snapshot/test/test_tensordict.py::TestGeneric::test_expand_with_singleton[device0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out1], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out2], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out3], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out4], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_00, snapshot/test/test_tensordict.py::TestGeneric::test_fromkeys, snapshot/test/test_tensordict.py::TestGeneric::test_from_any, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_list, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_userdict, snapshot/test/test_tensordict.py::TestGeneric::test_from_dataclass, snapshot/test/test_tensordict.py::TestGeneric::test_from_dict_instance, snapshot/test/test_tensordict.py::TestGeneric::test_getitem_nested, snapshot/test/test_tensordict.py::TestGeneric::test_inferred_view_size, snapshot/test/test_tensordict.py::TestGeneric::test_is_empty, snapshot/test/test_tensordict.py::TestGeneric::test_is_in, snapshot/test/test_tensordict.py::TestGeneric::test_keys_view, snapshot/test/test_tensordict.py::TestGeneric::test_mask_td[device0], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td_reset_bs]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test tensordict cuda jittor](#execution-test-tensordict-cuda-jittor) | Unblocked at collection on Jittor/compat 062d595e (12,180 nodes collected); 46 shared CPU/CUDA nodes pass on CPU (46/46) and 66 nodes pass on RTX 4090 CUDA (66/66 including test_create_on_device and 19 explicit cuda:0 device1 nodes across TestGeneric and TestTensorDictsRequiresGrad); remaining test_tensordict.py nodes are not scored. |
| NVIDIA / CUDA | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test utils cuda jittor](#execution-test-utils-cuda-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 062d595e; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 062d595e. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; Ascend 910B3 | 未验证 | [Jittor — test utils ascend jittor](#execution-test-utils-ascend-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 062d595e; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 062d595e. |

<a id="tutorials-sphinx-tuto-tensordict-keys-py"></a>

## 张量字段与嵌套键

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_keys.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_keys.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensordict-shapes-py"></a>

## 张量形状与批次操作

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_shapes.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict shapes.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-shapes-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-slicing-py"></a>

## 张量切片与索引

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_slicing.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_slicing.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensordict-memory-py"></a>

## 张量设备、共享内存与内存映射

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_memory.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 062d595e: jittor.compat.torch lacks StorageBase required by MemoryMappedTensor. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-module-py"></a>

## 具名输入输出网络模块

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_module.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict module.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-module-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-data-fashion-py"></a>

## TensorDict 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/data_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 062d595e: torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensorclass-fashion-py"></a>

## Tensorclass 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 062d595e: torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-streamed-tensordict-py"></a>

## 流式张量数据

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/streamed_tensordict.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/streamed tensordict.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-streamed-tensordict-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-export-py"></a>

## 模型导出

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/export.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 062d595e: LKJCholesky import now passes, then blocked by NotImplementedError because jittor.compat.torch does not implement torch.export.ExportedProgram.graph_module. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-preallocation-py"></a>

## 张量内存预分配

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_preallocation.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_preallocation.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 062d595e; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 062d595e; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensorclass-imagenet-py"></a>

## Tensorclass 批量加载与预处理加速

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_imagenet.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 062d595e: torchvision.datasets.ImageFolder is a stub without len() (plus missing hymenoptera_data dataset and torch.StorageBase for MemoryMappedTensor). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="execution-results"></a>

## 执行摘要

已记录 Jittor 官方测试运行：9 份；完整通过的节点/硬件组合：1162 个。

[测试范围与复现命令](testing.md) · `python tools/run_host_tests.py`

本仓主机契约测试：254 通过、5 跳过。

<a id="execution-test-utils-ascend-jittor"></a>

### Jittor — test utils ascend jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：The same official utility nodes run under the Jittor candidate and an independent native PyTorch oracle on the same Ascend chip; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils ascend torch](#execution-test-utils-ascend-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-ascend-torch"></a>

### PyTorch — test utils ascend torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.10.0+cpu

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-test-utils-cpu-jittor"></a>

### Jittor — test utils cpu jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 35 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：The same 35 official utility nodes run under the Jittor candidate (062d595e) and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cpu torch](#execution-test-utils-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 35 |

<a id="execution-test-utils-cpu-torch"></a>

### PyTorch — test utils cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 35 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 35 |

<a id="execution-test-utils-cuda-jittor"></a>

### Jittor — test utils cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 53 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：All 53 non-combinatorial official utility nodes (35 shared CPU/CUDA nodes plus all 18 explicit cuda:0 device1 remove_duplicates nodes) run under the Jittor candidate (062d595e) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cuda torch](#execution-test-utils-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 53 |

<a id="execution-test-utils-cuda-torch"></a>

### PyTorch — test utils cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 53 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 53 |

<a id="execution-test-tensorclass-cuda-jittor"></a>

### Jittor — test tensorclass cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：16 official tensorclass nodes (including explicit cuda:0 placement in test_device[device1]) run under the Jittor candidate (062d595e) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensorclass cuda torch](#execution-test-tensorclass-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-tensorclass-cuda-torch"></a>

### PyTorch — test tensorclass cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-functorch-cuda-jittor"></a>

### Jittor — test functorch cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：6 official TestPyTree nodes (including explicit cuda:0 transfer in test_device_map[dest1]) run under the Jittor candidate (062d595e) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test functorch cuda torch](#execution-test-functorch-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-test-functorch-cuda-torch"></a>

### PyTorch — test functorch cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

<a id="execution-test-tensordict-cpu-jittor"></a>

### Jittor — test tensordict cpu jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 46 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：The same 46 official TestGeneric and TestTensorDictsRequiresGrad nodes run under the Jittor candidate (062d595e) and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensordict cpu torch](#execution-test-tensordict-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 46 |

<a id="execution-test-tensordict-cpu-torch"></a>

### PyTorch — test tensordict cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 46 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 46 |

<a id="execution-test-tensordict-cuda-jittor"></a>

### Jittor — test tensordict cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 66 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：66 official TestGeneric and TestTensorDictsRequiresGrad nodes (46 shared CPU/CUDA nodes plus test_create_on_device and 19 explicit cuda:0 device1 nodes) run under the Jittor candidate (062d595e) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensordict cuda torch](#execution-test-tensordict-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 66 |

<a id="execution-test-tensordict-cuda-torch"></a>

### PyTorch — test tensordict cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 66 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 66 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-module-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict module.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

<a id="execution-test-nn-cpu-jittor"></a>

### Jittor — test nn cpu jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 465 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：All 465 passing official test_nn.py nodes (out of 475 collected; 8 failed, 2 skipped; 100% pass on TestInteractionType 45/45, TestSelectOutKeys 60/60, TestCompositeDist 55/55, TestEnsembleModule 8/8, TestAsTDM 8/8, TestSkipExisting 7/7, TestSIM 4/4, TestAddStateIndependentNormalScale 3/3, plus TestToModule 21/22 including nn.Transformer and test_cm_meta, TestTDModule 109/112 including test_reset_functional 3/3, TestTDSequence 102/103) run under the Jittor candidate (062d595e) and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test nn cpu torch](#execution-test-nn-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_nn.py) | 465 |

<a id="execution-test-nn-cpu-torch"></a>

### PyTorch — test nn cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 465 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_nn.py) | 465 |

<a id="execution-test-nn-cuda-jittor"></a>

### Jittor — test nn cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 465 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

对照：All 465 passing official test_nn.py nodes (out of 475 collected; 8 failed, 2 skipped; 100% pass on TestInteractionType 45/45, TestSelectOutKeys 60/60, TestCompositeDist 55/55, TestEnsembleModule 8/8, TestAsTDM 8/8, TestSkipExisting 7/7, TestSIM 4/4, TestAddStateIndependentNormalScale 3/3, plus TestToModule 21/22 including nn.Transformer and test_cm_meta, TestTDModule 109/112 including test_reset_functional 3/3, TestTDSequence 102/103) run under the Jittor candidate (062d595e) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test nn cuda torch](#execution-test-nn-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_nn.py) | 465 |

<a id="execution-test-nn-cuda-torch"></a>

### PyTorch — test nn cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 465 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_nn.py) | 465 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-shapes-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict shapes.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`

<a id="execution-tutorial-tutorials-sphinx-tuto-streamed-tensordict-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/streamed tensordict.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `062d595e9d62e84141e864ba2670e4aeddcf0037`
