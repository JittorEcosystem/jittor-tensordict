# Common-task benchmarks

[中文](benchmarks.md) · [README](../README.en.md)

Tasks cover TensorDict batch indexing plus clone, field selection plus clone, and stacking two batches. See `python tools/benchmark.py --help` for task names. They measure these operations through official APIs.

```bash
python tools/benchmark.py --backend jittor --device cpu --task stack --batch 32 --width 128 --warmup 5 --iterations 20 --output "$STATE/stack-candidate.json"
# In the separate PyTorch oracle environment, with matching parameters:
python tools/benchmark.py --backend torch --device cpu --task stack --batch 32 --width 128 --warmup 5 --iterations 20 --output "$STATE/stack-oracle.json"
```

Reports include verified backend identity, real device probe, synchronization each iteration, warmup, seed, input shape, pinned version and raw timings. Throughput means input rows/s. Timing covers the operation through completion synchronization. Output placement is checked each iteration. CUDA rejects ROCm ambiguity. Reports use new external files and include execution status.

Match shapes, threads/hardware, versions and iteration counts, establish numerical agreement first, then compare medians and raw samples. Device benchmark results are pending.
