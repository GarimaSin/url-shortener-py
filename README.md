# URL Shortener (Python)

This is a Python rewrite of the Go URL shortener project. It exposes two endpoints:
- POST /api/v1/data/shorten  (body: {"url": "https://example.com"})
- GET /<shortCode> -> redirect to original URL
