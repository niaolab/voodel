import os
import subprocess
import sys

import click

DEFAULT_TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")


@click.command(
    context_settings=dict(ignore_unknown_options=True, allow_extra_args=True)
)
@click.option("--custom-template-dir", default=None, help="Path to custom templates")
@click.pass_context
def main(ctx, custom_template_dir):
    extra_args = ctx.args

    template_dir = custom_template_dir or DEFAULT_TEMPLATES_DIR

    cmd = [
        sys.executable,
        "-m",
        "datamodel_code_generator",
        "--custom-template-dir",
        template_dir,
    ] + extra_args

    print("Running:", " ".join(cmd))
    subprocess.check_call(cmd)


if __name__ == "__main__":
    main()
