{
  "targets": [
    {
      "target_name": "tree_sitter_mql5_binding",
      "include_dirs": [
        "<!(node -e \"require('nan')\")",
        "src"
      ],
      "sources": [
        "bindings/node/binding.cc",
        "src/parser.c",
        "src/scanner.c"
      ],
      "cflags_c": [
        # src/scanner.c uses C11 `static_assert`; with -std=c99 it degrades to an
        # implicit function declaration, which GCC 14+ rejects outright.
        "-std=c17",
      ]
    }
  ]
}
