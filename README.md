# LLMBDA SDK

Python SDK for LLMBDA.

## Usage

Set your API key in `.env`:

```bash
LLMBDA_API_KEY=llmbda_...
```

Then call the optimizer:

```python
import LLMBDA

llmbda = LLMBDA.client()

result = llmbda.optimize(
    documents="long customer context",
    question="answer this question using the documents",
)
```

You can also pass the API key directly:

```python
import LLMBDA

llmbda = LLMBDA.client(api_key="llmbda_...")
```

For now, the SDK always calls `http://localhost:8000/v1/optimize` and uses
hardcoded default models:

- cheap: `gemini-2.5-flash-lite`
- expensive: `gemini-2.5-pro`

## Local inference smoke test

With the v0 backend running locally and `LLMBDA_API_KEY` set in `.env`, run:

```bash
python smoke_test_inference.py
```

The script sends sample documents and a sample question to `/v1/optimize` and
prints the JSON response.
