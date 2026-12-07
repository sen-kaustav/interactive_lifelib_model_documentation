# interactive_lifelib_model_documentation

Interactive documentation for [lifelib](https://lifelib.io) actuarial models.

## Setup

```
uv sync
```

## Models

`models/MYGA_US_S` is the multi-year guaranteed annuity model from lifelib 0.17.6
(`libraries/uslib/products/fixed_deferred_annuity`). The CSV files in `models/` are its
input tables; the model reads them from its parent folder, so keep them together.

```
uv run python -c "import modelx as mx; m = mx.read_model('models/MYGA_US_S'); print(m.Projection[1].result_cf().head(12))"
```

The contents of `models/` are copied from lifelib under the MIT licence
(`models/LICENSE-lifelib.txt`).
