# EkPal.in & KinlyPal.com — Companion Platform + Admin Backend

Unified, zero-dependency Python 3 + SQLite platform supporting both **EkPal.in** (India / Delhi-NCR) and **KinlyPal.com** (Global Virtual & NRI Families) from a single codebase and a no-code Admin Dashboard.

## Run Locally
```bash
python3 server.py
```
Then open:
- Website: `http://127.0.0.1:8000/`
- Admin Dashboard: `http://127.0.0.1:8000/admin` (Default PIN: `1234` — change it under **Admin PIN** after signing in).

## Free Hosting & Domain Connection (`ekpal.in` + `kinlypal.com`)
1. Deploy this folder as a Web Service on a free-tier Python host (such as **Render** or **PythonAnywhere**), or keep `public/` on **Cloudflare Pages** if you later switch the backend API URL.
2. In your hosting provider's Custom Domains settings, add both `ekpal.in` and `kinlypal.com`.
3. In your domain registrar's DNS panel (e.g., Cloudflare, Namecheap, GoDaddy, BigRock), add the `A` / `CNAME` records given by your host—the frontend automatically switches branding between **EkPal** (`ekpal.in`) and **KinlyPal** (`kinlypal.com`) based on the hostname.
