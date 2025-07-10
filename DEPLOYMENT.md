# Waldorf University Management System Deployment Guide

## Development Setup

1. Clone the repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Unix/MacOS:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the development server:
   ```bash
   # On Windows:
   .\start_dev.bat
   # On Unix/MacOS:
   ./start_dev.sh
   ```
   The development server will be available at http://localhost:5000

## Production Deployment

### Prerequisites
- Python 3.8+
- Supervisor (for process management)
- Redis (for Celery task queue)
- PostgreSQL (recommended for production database)

### Steps

1. Set up the production environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or .\venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. Configure the environment variables:
   - Create a `.env` file in the project root
   - Set the following variables:
     ```
     FLASK_APP=app.py
     FLASK_ENV=production
     DATABASE_URL=postgresql://user:password@localhost/waldorf_db
     SECRET_KEY=your-secure-secret-key
     ```

3. Initialize the database:
   ```bash
   python init_database.py
   ```

4. Configure Supervisor:
   - Copy `supervisor.conf` to `/etc/supervisor/conf.d/waldorf.conf`
   - Update paths in the configuration file
   - Restart Supervisor:
     ```bash
     sudo supervisorctl reread
     sudo supervisorctl update
     sudo supervisorctl start waldorf_university
     ```

5. Start the production server:
   ```bash
   # On Windows:
   .\start_prod.bat
   # On Unix/MacOS:
   ./start_prod.sh
   ```

### SSL/HTTPS Setup

1. Obtain SSL certificates (e.g., from Let's Encrypt)
2. Update `gunicorn_config.py`:
   - Uncomment and set `keyfile` and `certfile` paths
   - Update `bind` to use HTTPS port (usually 443)

### Monitoring

- Check application logs:
  ```bash
  tail -f /var/log/supervisor/waldorf_university.log
  ```
- Monitor Celery workers:
  ```bash
  tail -f /var/log/supervisor/waldorf_celery.log
  ```

### Backup

- Regular database backups are stored in the `backups/` directory
- Configure cron jobs for automated backups:
  ```bash
  0 0 * * * /path/to/project/backup_database.sh
  ```

## Troubleshooting

1. If the server doesn't start:
   - Check if port 5000 is already in use
   - Verify virtual environment is activated
   - Check log files for errors

2. Database connection issues:
   - Verify PostgreSQL is running
   - Check database credentials
   - Ensure database exists and is accessible

3. Permission errors:
   - Check file/directory permissions
   - Verify user permissions for log directories

## Security Considerations

1. Always use HTTPS in production
2. Keep dependencies updated
3. Use strong passwords and secret keys
4. Regularly backup the database
5. Monitor system resources and logs
6. Follow security best practices for Flask applications 