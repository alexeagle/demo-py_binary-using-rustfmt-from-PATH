load(":defs.bzl", "add_to_path")
load("@bazel_lib//lib:run_binary.bzl", "run_binary")
load("@aspect_rules_py//py:defs.bzl", "py_binary")

add_to_path(
    name = "rustfmt.PATH",
    tool = "@rules_rust//tools/upstream_wrapper:rustfmt",
)

py_binary(
    name = "my_tool",
    srcs = ["__main__.py"],
    main = "__main__.py",
    data = [
        "rustfmt.PATH",
        "@rules_rust//tools/upstream_wrapper:rustfmt",
    ],
)

# Creates a rust file that prints the message given by args[0]
run_binary(
    name = "use_my_tool",
    tool = ":my_tool",
    args = ["HelloWorld", "--output", "$(execpath output.rs)"],
    outs = ["output.rs"],
)
