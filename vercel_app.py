"""ASGI entrypoint used by Vercel to serve the Gradio application."""

import gradio as gr
from fastapi import FastAPI

from app import build_demo


demo, _ = build_demo()
app = gr.mount_gradio_app(FastAPI(), demo, path="/")
