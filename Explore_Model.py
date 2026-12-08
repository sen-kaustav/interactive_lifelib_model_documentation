# /// script
# dependencies = [
#     "marimo",
#     "modelx==0.33.0",
#     "modelx-dependency-viewer",
#     "pandas==3.1.2",
#     "polars==2.2.0",
# ]
# requires-python = ">=3.14"
#
# [tool.uv.sources]
# modelx-dependency-viewer = { git = "https://github.com/sen-kaustav/modelx_dependency_viewer" }
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _(Path):
    model_path = Path("models", "Fixed Deferred Annuity", "MYGA_US_S")
    return (model_path,)


@app.cell(expand_output=True)
def _(DependencyViewer, mo, model_path):
    model_dependency_widget = mo.ui.anywidget(DependencyViewer(model_path, formula="claims"))
    model_dependency_widget
    return (model_dependency_widget,)


@app.cell
def _(model_dependency_widget):
    model_dependency_widget.to_frame()


@app.cell
def _(model, pl):
    model_point_id = 1
    projection_space = model.Projection[model_point_id]
    proj_len = range(projection_space.proj_len())
    df = pl.DataFrame(
        {
            "proj_months": proj_len,
            "claims_pp_death": [
                projection_space.claim_pp(t, "DEATH") for t in proj_len
            ],
            "pols_decr_death": [
                projection_space.pols_decr(t, "DEATH") for t in proj_len
            ],
            "claims_pp_annuitization": [
                projection_space.claim_pp(t, "ANNUITIZATION") for t in proj_len
            ],
            "pols_decr_annuitization": [
                projection_space.pols_decr(t, "ANNUITIZATION") for t in proj_len
            ],
        }
    ).with_columns(proj_year=pl.col("proj_months") // 12 + 1)

    df
    return (projection_space,)


@app.cell
def _(projection_space):
    projection_space


@app.cell
def _(model_path, mx):
    model = mx.read_model(model_path)
    return (model,)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import modelx as mx
    import polars as pl
    from pathlib import Path
    from modelx_dependency_viewer import DependencyViewer

    return DependencyViewer, Path, mx, pl


if __name__ == "__main__":
    app.run()
