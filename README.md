# Valentine Quest Web App

This small Flask app turns the `val.py` CLI experience into a simple web experience you can send as a gift.

Quick start:

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

3. Open http://127.0.0.1:5000 in your browser.

Customizing:
- Replace the `image_url` in `app.py` with a photo or song link.
- Change `app.secret_key` to a secure random value before sharing publicly.

Using your own final photo:
- While the app is running you can upload your final image from the finale page using the "Upload Image" button. The app will save it to `static/images/finale.jpg` and show it on the success screen.
- Or, place a file named `finale.jpg` (or `finale.png`) into `static/images/` before running the app.

Security note:
- If you plan to publish this publicly, change the secret key, validate uploads more strictly, and consider removing the upload endpoint or protecting it behind authentication.
