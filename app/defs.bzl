def _add_to_path_impl(ctx):
    # avoid 'executable' provided by an executable rule 'add_to_path' should be created by the same rule.
    exec = ctx.actions.declare_file(ctx.label.name)
    ctx.actions.write(
        output = exec,
        content = "#!/usr/bin/env sh\nexec {}".format(ctx.file.tool.path),
    )
    return [
        DefaultInfo(
            files = ctx.attr.tool[DefaultInfo].files,
            runfiles = ctx.attr.tool[DefaultInfo].default_runfiles,
            executable = exec,
        ),
        RunEnvironmentInfo(
            environment = {
                "PATH": ctx.file.tool.path,
            },
        ),
    ]

add_to_path = rule(
    implementation = _add_to_path_impl,
    attrs = {
        "tool": attr.label(mandatory = True, allow_single_file = True),
    },
    executable = True,
)
