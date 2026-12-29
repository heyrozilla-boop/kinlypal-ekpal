# EkPal.in & KinlyPal.com

Unified, zero-dependency Python 3 + SQLite platform for **EkPal.in** (India / Delhi NCR) and **KinlyPal.com** (people abroad). One codebase serves both brands from the request `Host` header.

- **ekpal.in:** bilingual Hindi + English, in-person non-intimate companionship only in Delhi NCR (Delhi, Noida, Greater Noida, Gurugram, Faridabad, Ghaziabad) plus virtual companionship across India. Email `hello@ekpal.in`.
- **kinlypal.com:** 100% English, people abroad only. Virtual companionship plus Delhi NCR in-person bookings for visitors and for parents or loved ones in Delhi NCR. Email `hello@kinlypal.com`.

Every public page is **100% Strictly Non-Intimate · Non-Physical · Platonic Companionship**.

## Run locally

```bash
python3 server.py
```

Then open:

- Website: `http://127.0.0.1:8000/`
- Admin Dashboard: `http://127.0.0.1:8000/admin` (Default PIN: `1234` — change it under **Admin PIN** after signing in)

Simulate a production hostname:

```bash
curl -sI -H "Host: ekpal.in" http://127.0.0.1:8000/
curl -sI -H "Host: kinlypal.com" http://127.0.0.1:8000/coffee-buddy
```

## Tests

```bash
python3 -m unittest test_server.py
python3 scripts/check_parity.py
python3 scripts/submit_indexnow.py --dry-run
```

`scripts/check_parity.py` starts `server.py` locally, sends `Host: ekpal.in` and `Host: kinlypal.com`, and asserts status, title, H1, canonical, pledge wording, crawl files, redirects, and booking API.

## Production deploy on a Linux VPS (nginx)

This is the production path. It does **not** use Cloudflare Workers or Pages. Keep this app in its own folder, for example `/var/www/kinlypal-ekpal`. Do not edit nginx files that belong to other sites on the same VPS. Do not change DNS from this repository.

The Python server handles:

- host-based brand switching
- per-page titles, descriptions, canonicals, H1, and JSON-LD
- `/vacation-buddy` → `/tour-and-vacation-buddy` 301
- `/stories` alias used on the live sites
- per-brand `/robots.txt`, `/sitemap.xml`, `/llms.txt`
- `www` → apex `301` redirects, including when nginx is not in front
- IndexNow key file and `scripts/submit_indexnow.py`
- booking, newsletter, and admin APIs

### 1. Copy the app

```bash
sudo mkdir -p /var/www/kinlypal-ekpal /var/www/letsencrypt
sudo rsync -a --delete --exclude data --exclude .git ./ /var/www/kinlypal-ekpal/
sudo chown -R www-data:www-data /var/www/kinlypal-ekpal
```

### 2. systemd

```bash
sudo cp /var/www/kinlypal-ekpal/deploy/systemd/kinlypal-ekpal.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now kinlypal-ekpal
sudo systemctl status kinlypal-ekpal
```

Change `ADMIN_PIN` in the unit before exposing the admin dashboard.

### 3. nginx

Install only these two site files:

```bash
sudo cp /var/www/kinlypal-ekpal/deploy/nginx/kinlypal-ekpal-upstream.conf /etc/nginx/conf.d/
sudo cp /var/www/kinlypal-ekpal/deploy/nginx/ekpal.in.conf /etc/nginx/sites-available/
sudo cp /var/www/kinlypal-ekpal/deploy/nginx/kinlypal.com.conf /etc/nginx/sites-available/
sudo ln -s /etc/nginx/sites-available/ekpal.in.conf /etc/nginx/sites-enabled/ekpal.in.conf
sudo ln -s /etc/nginx/sites-available/kinlypal.com.conf /etc/nginx/sites-enabled/kinlypal.com.conf
```

Then:

```bash
sudo nginx -t
sudo systemctl reload nginx
```

The sample blocks:

- send `www` to the matching apex host
- leave `/.well-known/acme-challenge/` on HTTP for Let's Encrypt
- proxy HTTPS traffic to `127.0.0.1:8000` with the original `Host` header so brand switching works

Issue certificates after the hostnames resolve to this VPS:

```bash
sudo certbot --nginx -d ekpal.in -d www.ekpal.in
sudo certbot --nginx -d kinlypal.com -d www.kinlypal.com
```

Until certificates exist, comment out the `listen 443` server blocks or obtain certs with `certbot certonly --webroot -w /var/www/letsencrypt`.

### 4. Verify on the VPS

```bash
curl -sI -H "Host: ekpal.in" http://127.0.0.1:8000/coffee-buddy
curl -s  -H "Host: kinlypal.com" http://127.0.0.1:8000/ | grep -i "<title>"
python3 /var/www/kinlypal-ekpal/scripts/check_parity.py --base http://127.0.0.1:8000
python3 /var/www/kinlypal-ekpal/scripts/submit_indexnow.py
```

After each production deploy, submit the current sitemap URLs to IndexNow with the command above. The key file is served at `https://ekpal.in/fab074c290f50798a742824f8d1f93ab.txt` and `https://kinlypal.com/fab074c290f50798a742824f8d1f93ab.txt`.
