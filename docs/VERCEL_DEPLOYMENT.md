# Vercel Deployment

Vercel serves the interactive Gradio app through the ASGI adapter in
`vercel_app.py`. Configure the Vercel project with the repository root (`./`)
as its root directory and **Python** as its framework preset. The
`pyproject.toml` entrypoint setting points the Python runtime at
`vercel_app:app`.

`vercel.json` excludes tests, documentation, static-site files, and other
non-runtime assets from the function bundle. Keep the bundle below Vercel's
Python function size limit when changing runtime dependencies.

The app accepts a Gemini API key in its **API Key & Model Settings** panel for
the current session. For a default key, add `GEMINI_API_KEY` to the Vercel
project's environment variables; do not commit the key to the repository.

Vercel's Python runtime is serverless. Confirm PDF uploads and longer Gemini
requests work within the deployed function's request and duration limits.
