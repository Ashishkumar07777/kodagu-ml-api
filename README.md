# Kodagu Landslide ML API — Railway Deployment

## Folder structure you need to upload

```
ml-api/
├── app.py
├── predictor.py
├── requirements.txt
├── Procfile
├── railway.json
├── .gitignore
├── models/
│   └── xgb_static_model.json        ← copy from your local machine
└── data_features/
    ├── terrain/
    │   ├── elevation_utm43.tif       ← copy from your local machine
    │   ├── slope_deg_utm43.tif
    │   ├── aspect_utm43.tif
    │   ├── profile_curvature_utm43.tif
    │   └── plan_curvature_utm43.tif
    ├── vegetation/
    │   └── ndvi_utm43.tif
    └── climate/
        └── rainfall_mean_utm43.tif
```

## Step 1 — Copy your model and raster files

From your local machine, copy these files into the correct folders:

**Model file** (from your local path):
```
C:\Users\shreyx\Desktop\projects\landslide_detection\Phase model\Vamsi made model and deployment\xgb_static_model.json
→ ml-api/models/xgb_static_model.json
```

**Raster .tif files** (from your local path):
```
C:\Users\shreyx\Desktop\projects\landslide_detection\data_features\terrain\*.tif
→ ml-api/data_features/terrain/

C:\Users\shreyx\Desktop\projects\landslide_detection\data_features\vegetation\ndvi_utm43.tif
→ ml-api/data_features/vegetation/

C:\Users\shreyx\Desktop\projects\landslide_detection\data_features\climate\rainfall_mean_utm43.tif
→ ml-api/data_features/climate/
```

## Step 2 — Push to GitHub

```bash
cd ml-api
git init
git add .
git commit -m "Initial ML API deployment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/kodagu-ml-api.git
git push -u origin main
```

> Note: .tif files are large. If they are over 100MB total, use Git LFS:
> `git lfs install && git lfs track "*.tif" && git add .gitattributes`

## Step 3 — Deploy on Railway

1. Go to https://railway.app and sign in with GitHub
2. Click **New Project** → **Deploy from GitHub repo**
3. Select your `kodagu-ml-api` repo
4. Railway auto-detects Python and builds it
5. Once deployed, go to **Settings → Networking → Generate Domain**
6. Copy the public URL (e.g. `https://kodagu-ml-api-production.up.railway.app`)

## Step 4 — Test it

Open in browser:
```
https://your-railway-url.up.railway.app/health
https://your-railway-url.up.railway.app/predict?lat=12.42&lon=75.74
```

You should see a JSON response with susceptibility, rainfall, alert, and time_window.

## Step 5 — Add the URL to your Replit project

In Replit Secrets, add:
```
ML_API_URL = https://your-railway-url.up.railway.app
```

## Important notes

- **Free Railway tier**: 500 hours/month, enough for development and demos
- **Cold starts**: First request after inactivity may take 10–15 seconds (Railway spins down idle services)
- **File size**: If your .tif files are very large (>500MB total), consider using Railway's volume storage or uploading them to Google Cloud Storage and fetching on startup
