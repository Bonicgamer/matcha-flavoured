from beet import Context, Project, ProjectBuilder, subproject, load_config
from .version_info import get_version_string

def beet_default(ctx: Context):
    ctx.require("matcha_flavoured.version_info")

    if ctx.data:
        ctx.data.description = ctx.template.render_json(ctx.data.description)
    if ctx.assets:
        ctx.assets.description = ctx.template.render_json(ctx.assets.description)

def output(ctx: Context):
    build_dir = ctx.meta["broadcast_directory"] / "build"

    zipped = ""
    if ctx.meta.get("release", False):
        zipped = ".zip"

    version = get_version_string(ctx).replace('.', '_')

    if ctx.data:
        ctx.data.save(path=build_dir / f'{ctx.project_id}_DP_{version}{zipped}', overwrite=True)
    if ctx.assets:
        ctx.assets.save(path=build_dir / f'{ctx.project_id}_RP_{version}{zipped}', overwrite=True)
