# Kite City: The Great Run

A 3D Streamlit game: fly Sunbird through a four-round rooftop kite match, then race through Old Town to catch the runaway kite. The scene is rendered with Three.js and includes keyboard and touch controls.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Publish on Streamlit Community Cloud

1. Push this folder to a GitHub repository you can administer.
2. Sign in at [share.streamlit.io](https://share.streamlit.io/) with GitHub and choose **Create app**.
3. Select the repository, branch, and `app.py`, then deploy.

Community Cloud deploys from GitHub, so the repository must be connected to the publishing account. Keep `app.py` and `game.html` together at the repository root. The game loads Three.js from a public CDN, so players need an internet connection.
