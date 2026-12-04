# attestdb (renamed fabricdb)

`attestdb` is now [`fabricdb`](https://pypi.org/project/fabricdb/). Install `fabricdb` and
`import fabricdb`.

This package depends on fabricdb and keeps, for one release, `import attestdb`,
`python -m attestdb.<module>` and the `attest*` commands. Each warns that it is renamed. Stores
ending in `.attest` open unchanged; `fabricdb migrate-store <path>` renames one to `.fab`.
