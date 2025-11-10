# `uv pip install` and git lock issue

To reproduce:

```bash
uv venv

# works fine
uv pip install ./lib_a ./lib_b

# put the repository in a dirty state
echo "# a comment" >> lib_a/setup.py
# fails
uv pip install ./lib_a ./lib_b
```
