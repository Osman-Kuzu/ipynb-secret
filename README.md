# ipynb-secret

A notebook output cell can hold a token after the run is forgotten. ipynb-secret runs hush on sources and outputs.

```
python ipynb-secret.py n.ipynb
```

```
ipynb-secret: 1 (assignment)
```

It imports hush from the sibling hush directory. Exit code is 1 when hush finds a secret. It does not strip the notebook and it does not upload it.

```
python test_ipynb-secret.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): A rewrite mode that clears output cells.
