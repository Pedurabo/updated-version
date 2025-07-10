# Waldorf University Management System - Deployment Guide

## Production Deployment Steps

### 1. System Requirements

- Python 3.8+
- PostgreSQL 12+
- Redis 6+
- Nginx
- Supervisor

### 2. Installation

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Setup

1. Copy `.env.example` to `.env`
2. Update environment variables:
   - Set `FLASK_ENV=production`
   - Set strong `SECRET_KEY`
   - Configure database URL
   - Set email settings
   - Configure Redis
   - Set security parameters

### 4. Database Setup

```bash
# Initialize database
python run.py init-db

# Run migrations
flask db upgrade
```

### 5. Gunicorn Setup

```bash
# Test Gunicorn
gunicorn -c gunicorn_config.py wsgi:app

# Configure Supervisor
sudo cp supervisor.conf /etc/supervisor/conf.d/waldorf_university.conf
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start waldorf_university
```

### 6. Nginx Configuration

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /path/to/waldorf_university/static;
        expires 30d;
    }

    location /uploads {
        alias /path/to/waldorf_university/uploads;
        internal;
    }
}
```

### 7. SSL/TLS Setup

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d your-domain.com
```

### 8. Security Checklist

- [ ] Set secure permissions on files/directories
- [ ] Configure firewall rules
- [ ] Enable HTTPS only
- [ ] Set secure cookie settings
- [ ] Configure CORS properly
- [ ] Set up rate limiting
- [ ] Enable CSRF protection
- [ ] Configure security headers

### 9. Monitoring Setup

1. Configure logging:
   ```bash
   mkdir -p /var/log/waldorf_university
   chown -R www-data:www-data /var/log/waldorf_university
   ```

2. Set up monitoring tools:
   - Prometheus for metrics
   - Grafana for visualization
   - ELK Stack for log analysis

### 10. Backup Strategy

1. Database backups:
   ```bash
   # Daily backup script
   pg_dump waldorf_db > /backups/waldorf_$(date +%Y%m%d).sql
   ```

2. File backups:
   ```bash
   # Backup uploads and configurations
   rsync -av /path/to/waldorf_university/uploads /backups/
   ```

### 11. Scaling Considerations

- Configure Redis for session management
- Set up Celery for background tasks
- Use CDN for static assets
- Configure caching properly
- Consider load balancing for high traffic

### 12. Maintenance

1. Regular updates:
   ```bash
   # Update dependencies
   pip install --upgrade -r requirements.txt
   
   # Run database migrations
   flask db upgrade
   ```

2. Log rotation:
   ```bash
   # Configure logrotate
   sudo cp logrotate.conf /etc/logrotate.d/waldorf_university
   ```

### 13. Troubleshooting

Common issues and solutions:

1. Application not starting:
   - Check logs: `tail -f /var/log/supervisor/waldorf_university.log`
   - Verify permissions
   - Check configuration files

2. Database connection issues:
   - Verify database URL
   - Check PostgreSQL logs
   - Test connection manually

3. Static files not loading:
   - Check Nginx configuration
   - Verify file permissions
   - Clear browser cache

### 14. Performance Optimization

1. Enable caching:
   ```python
   # Configure Redis cache
   CACHE_TYPE = 'redis'
   CACHE_REDIS_URL = 'redis://localhost:6379/0'
   ```

2. Optimize database:
   - Add indexes
   - Configure connection pool
   - Set up query caching

3. Static file handling:
   - Enable compression
   - Set proper cache headers
   - Use CDN for large files

### 15. Monitoring Commands

```bash
# Check application status
sudo supervisorctl status waldorf_university

# View logs
tail -f /var/log/supervisor/waldorf_university.log

# Monitor system resources
htop

# Check Nginx status
sudo systemctl status nginx
```

### 16. Rollback Procedure

1. Database rollback:
   ```bash
   # Revert last migration
   flask db downgrade
   ```

2. Application rollback:
   ```bash
   # Switch to previous version
   git checkout <previous-tag>
   
   # Restart application
   sudo supervisorctl restart waldorf_university
   ```

### 17. Contact Information

For support:
- Technical issues: tech@waldorfuniversity.edu
- Security concerns: security@waldorfuniversity.edu
- Emergency support: +1 (555) 123-4567 