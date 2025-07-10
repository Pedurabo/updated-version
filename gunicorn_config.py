import multiprocessing

# Server socket
bind = "0.0.0.0:5000"
backlog = 2048

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = 'sync'
worker_connections = 1000
timeout = 30
keepalive = 2

# Process naming
proc_name = 'waldorf_university'
pidfile = '/tmp/waldorf_university.pid'

# Logging
accesslog = '-'
errorlog = '-'
loglevel = 'info'

# SSL (uncomment and modify for HTTPS)
# keyfile = 'path/to/keyfile'
# certfile = 'path/to/certfile'

# Server mechanics
daemon = False
reload = False
spew = False

# Server security
limit_request_line = 4096
limit_request_fields = 100
limit_request_field_size = 8190 