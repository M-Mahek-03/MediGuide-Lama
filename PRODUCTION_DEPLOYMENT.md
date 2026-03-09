# Mediguide AI - Production Deployment Guide

## 🚀 Deploying to Production

This guide covers deploying Mediguide AI to a production environment.

---

## Prerequisites

- Linux server (Ubuntu 20.04+ recommended)
- 16GB+ RAM
- 20GB+ disk space
- Python 3.10+
- Domain name (optional, for HTTPS)
- Firewall access to configure ports

---

## Step 1: Server Setup

### 1.1 Update System
```bash
sudo apt update && sudo apt upgrade -y
```

### 1.2 Install Dependencies
```bash
sudo apt install -y python3-pip python3-venv nginx certbot python3-certbot-nginx
```

### 1.3 Create Application User
```bash
sudo useradd -m -s /bin/bash mediguide
sudo su - mediguide
```

---

## Step 2: Deploy Application

### 2.1 Upload Files
```bash
# From your local machine
scp -r mediguide_ai/ mediguide@your-server:/home/mediguide/
```

### 2.2 Set Up Virtual Environment
```bash
cd /home/mediguide/mediguide_ai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2.3 Download Models
```bash
python download_models_auto.py
```

---

## Step 3: Configure Production Settings

### 3.1 Generate Secure API Key
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3.2 Update .env File
```bash
nano .env
```

```env
MEDIGUIDE_API_KEY=<your-generated-secure-key>
API_HOST=127.0.0.1
API_PORT=8000
```

### 3.3 Create Systemd Service
```bash
sudo nano /etc/systemd/system/mediguide.service
```

```ini
[Unit]
Description=Mediguide AI API Server
After=network.target

[Service]
Type=simple
User=mediguide
WorkingDirectory=/home/mediguide/mediguide_ai
Environment="PATH=/home/mediguide/mediguide_ai/venv/bin"
ExecStart=/home/mediguide/mediguide_ai/venv/bin/gunicorn api_server:app -w 4 -k uvicorn.workers.UvicornWorker --bind 127.0.0.1:8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### 3.4 Install Gunicorn
```bash
source venv/bin/activate
pip install gunicorn
```

### 3.5 Enable and Start Service
```bash
sudo systemctl daemon-reload
sudo systemctl enable mediguide
sudo systemctl start mediguide
sudo systemctl status mediguide
```

---

## Step 4: Configure Nginx Reverse Proxy

### 4.1 Create Nginx Configuration
```bash
sudo nano /etc/nginx/sites-available/mediguide
```

```nginx
server {
    listen 80;
    server_name your-domain.com;  # Replace with your domain

    client_max_body_size 10M;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts for long-running requests
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
```

### 4.2 Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/mediguide /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## Step 5: Set Up HTTPS (SSL)

### 5.1 Install SSL Certificate
```bash
sudo certbot --nginx -d your-domain.com
```

### 5.2 Auto-Renewal
```bash
sudo certbot renew --dry-run
```

---

## Step 6: Configure Firewall

```bash
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw enable
```

---

## Step 7: Monitoring and Logging

### 7.1 View Application Logs
```bash
sudo journalctl -u mediguide -f
```

### 7.2 View Nginx Logs
```bash
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### 7.3 Set Up Log Rotation
```bash
sudo nano /etc/logrotate.d/mediguide
```

```
/var/log/mediguide/*.log {
    daily
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 mediguide mediguide
    sharedscripts
}
```

---

## Step 8: Performance Optimization

### 8.1 Adjust Gunicorn Workers
```bash
# Edit systemd service
sudo nano /etc/systemd/system/mediguide.service

# Change workers based on CPU cores
# Formula: (2 x CPU cores) + 1
ExecStart=... -w 8 ...  # For 4 CPU cores
```

### 8.2 Enable Caching (Optional)
Install Redis for caching common queries:

```bash
sudo apt install redis-server
pip install redis
```

---

## Step 9: Security Hardening

### 9.1 Rate Limiting
Add to `api_server.py`:

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/chat")
@limiter.limit("10/minute")
async def chat(...):
    ...
```

### 9.2 CORS Configuration
Update `api_server.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-website.com"],  # Specific domain
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)
```

### 9.3 Fail2Ban (Brute Force Protection)
```bash
sudo apt install fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

---

## Step 10: Backup Strategy

### 10.1 Backup Script
```bash
nano /home/mediguide/backup.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/home/mediguide/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup models
tar -czf $BACKUP_DIR/models_$DATE.tar.gz /home/mediguide/mediguide_ai/models/

# Backup configuration
cp /home/mediguide/mediguide_ai/.env $BACKUP_DIR/env_$DATE

# Keep only last 7 days
find $BACKUP_DIR -type f -mtime +7 -delete
```

### 10.2 Schedule Backups
```bash
crontab -e

# Add daily backup at 2 AM
0 2 * * * /home/mediguide/backup.sh
```

---

## Step 11: Health Monitoring

### 11.1 Create Health Check Script
```bash
nano /home/mediguide/health_check.sh
```

```bash
#!/bin/bash
HEALTH_URL="http://localhost:8000/health"
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" $HEALTH_URL)

if [ $RESPONSE -ne 200 ]; then
    echo "Health check failed! Status: $RESPONSE"
    sudo systemctl restart mediguide
    # Send alert (email, Slack, etc.)
fi
```

### 11.2 Schedule Health Checks
```bash
crontab -e

# Check every 5 minutes
*/5 * * * * /home/mediguide/health_check.sh
```

---

## Step 12: Update Procedure

### 12.1 Update Application
```bash
cd /home/mediguide/mediguide_ai
git pull  # If using git
source venv/bin/activate
pip install -r requirements.txt --upgrade
sudo systemctl restart mediguide
```

### 12.2 Zero-Downtime Updates
Use multiple workers and rolling restart:

```bash
# Reload without downtime
sudo systemctl reload mediguide
```

---

## Testing Production Deployment

### Test API Endpoint
```bash
curl -X POST "https://your-domain.com/chat" \
  -H "Authorization: Bearer your-production-api-key" \
  -H "Content-Type: application/json" \
  -d '{"message": "What are symptoms of fever?", "language": "en"}'
```

### Load Testing
```bash
# Install Apache Bench
sudo apt install apache2-utils

# Test with 100 requests, 10 concurrent
ab -n 100 -c 10 -H "Authorization: Bearer your-api-key" \
   -p test_payload.json -T application/json \
   https://your-domain.com/chat
```

---

## Monitoring Tools (Optional)

### Prometheus + Grafana
```bash
# Install Prometheus
sudo apt install prometheus

# Install Grafana
sudo apt install grafana

# Configure dashboards for:
# - Request rate
# - Response time
# - Error rate
# - Memory usage
# - CPU usage
```

### Application Performance Monitoring
```bash
# Install New Relic or DataDog agent
pip install newrelic
# Configure according to provider docs
```

---

## Troubleshooting Production Issues

### Service Won't Start
```bash
sudo journalctl -u mediguide -n 50
sudo systemctl status mediguide
```

### High Memory Usage
```bash
# Check memory
free -h
htop

# Reduce Gunicorn workers
sudo nano /etc/systemd/system/mediguide.service
# Reduce -w parameter
```

### Slow Responses
```bash
# Check CPU usage
top

# Check disk I/O
iostat

# Consider:
# - Adding more workers
# - Using GPU
# - Implementing caching
# - Load balancing across multiple servers
```

---

## Scaling Strategies

### Horizontal Scaling
1. Deploy multiple instances
2. Use load balancer (nginx, HAProxy, AWS ELB)
3. Share models via NFS or S3

### Vertical Scaling
1. Upgrade server resources (CPU, RAM)
2. Use GPU for faster inference
3. Optimize model (quantization, pruning)

### Database for Caching
```bash
# Use PostgreSQL for query caching
sudo apt install postgresql
pip install psycopg2-binary
```

---

## Cost Optimization

### Cloud Deployment Costs
- **AWS EC2 t3.xlarge:** ~$150/month
- **Google Cloud n1-standard-4:** ~$140/month
- **DigitalOcean 8GB:** ~$48/month

### Reduce Costs
1. Use spot instances (AWS, GCP)
2. Auto-scaling based on traffic
3. Cache common queries
4. Use CDN for static content

---

## Compliance and Legal

### HIPAA Compliance (if applicable)
- Encrypt data in transit (HTTPS)
- Encrypt data at rest
- Implement audit logging
- Sign Business Associate Agreement (BAA)
- Regular security audits

### GDPR Compliance
- Implement data retention policies
- Allow users to delete their data
- Privacy policy and terms of service
- Cookie consent (if applicable)

---

## Support and Maintenance

### Regular Maintenance Tasks
- [ ] Weekly: Check logs for errors
- [ ] Weekly: Review API usage metrics
- [ ] Monthly: Update dependencies
- [ ] Monthly: Security patches
- [ ] Quarterly: Performance optimization
- [ ] Quarterly: Backup restoration test

---

## Production Checklist

- [ ] Secure API key generated
- [ ] HTTPS enabled
- [ ] Firewall configured
- [ ] Rate limiting enabled
- [ ] Monitoring set up
- [ ] Backups configured
- [ ] Health checks running
- [ ] Logs rotation configured
- [ ] Documentation updated
- [ ] Team trained on deployment
- [ ] Incident response plan ready
- [ ] Load testing completed
- [ ] Security audit passed

---

**Your Mediguide AI is now production-ready!** 🚀
