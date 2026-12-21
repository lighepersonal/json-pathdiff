# json-pathdiff

Report changed JSON values with JSON Pointer paths.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`before.json`**

```text
{"a/b":[1]}
```

**`after.json`**

```text
{"a/b":[1,2]}
```

```sh
cd examples
python3 ../cli.py before.json after.json
```

```text
{"op": "add", "path": "/a~1b/1", "after": 2}
```

Object key order is ignored. Arrays are compared by index. Additions and removals include the value that appeared or disappeared. An empty path identifies the document root.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
