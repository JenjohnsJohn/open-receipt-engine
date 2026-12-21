# open-receipt-engine

Render a repeatable text receipt from item quantities and unit amounts.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `receipt([("Tea",2,150)])` from app.py for a total of 300 minor units. Printing the same input again produces the same text.

## Limitations

One currency. No fiscal integration or tax calculation.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
