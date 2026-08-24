# Workflow Mutation Paths

`workflows/leonardo_hunyuan3d_2mv_api.json` is the only workflow submitted by
automation. Each baseline setting has exactly one API-format mutation path:

| Baseline setting | API workflow path |
|---|---|
| `front` input | `2.inputs.image` |
| `left` input | `3.inputs.image` |
| `back` input | `4.inputs.image` |
| `right` input | `5.inputs.image` |
| `auraflow_shift` | `11.inputs.shift` |
| `latent_resolution` | `12.inputs.resolution` |
| `latent_batch_size` | `12.inputs.batch_size` |
| `seed` | `13.inputs.seed` |
| `steps` | `13.inputs.steps` |
| `cfg` | `13.inputs.cfg` |
| `sampler` | `13.inputs.sampler_name` |
| `scheduler` | `13.inputs.scheduler` |
| `denoise` | `13.inputs.denoise` |
| `num_chunks` | `14.inputs.num_chunks` |
| `octree_resolution` | `14.inputs.octree_resolution` |
| `mesh_algorithm` | `15.inputs.algorithm` |
| `threshold` | `15.inputs.threshold` |

The checkpoint is fixed at `1.inputs.ckpt_name`. The GLB output prefix is fixed
at `16.inputs.filename_prefix` and is not a sweep parameter.
