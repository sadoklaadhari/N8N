# N8N Local Development Environment

Complete local n8n (workflow automation platform) setup with Docker Compose, including PostgreSQL database and Redis cache.

## Project Structure

```
N8N/
├── docker-compose.yml      # Main Docker Compose configuration
├── .env                    # Environment variables
├── start.sh               # Linux/Mac startup script
├── start.bat              # Windows startup script
├── stop.sh                # Linux/Mac stop script
├── stop.bat               # Windows stop script
├── workflows/             # Workflow files directory
├── credentials/           # Credentials storage
├── logs/                  # Application logs
└── README.md              # This file
```

## Prerequisites

- **Docker Desktop** installed and running
- **Docker Compose** (included with Docker Desktop)
- Minimum 4GB RAM available for Docker
- Ports available: 5678 (n8n), 5432 (PostgreSQL), 6379 (Redis)

## Quick Start

### On Windows:
```batch
.\start.bat
```

### On Linux/Mac:
```bash
chmod +x start.sh stop.sh
./start.sh
```

### Using Docker Compose directly:
```bash
docker-compose up -d
```

## Services

### N8N Workflow Engine
- **URL**: http://localhost:5678
- **Port**: 5678
- **Container**: n8n_main
- Latest n8n image with PostgreSQL backend

### PostgreSQL Database
- **Host**: localhost:5432
- **Database**: n8n
- **User**: n8n
- **Password**: n8n_password
- **Container**: n8n_postgres
- Data persists in `postgres_data` volume

### Redis Cache
- **Host**: localhost:6379
- **Port**: 6379
- **Container**: n8n_redis
- Used for caching and job queues

## Configuration

Edit `.env` file to customize settings:

```env
# Database
DB_NAME=n8n
DB_USER=n8n
DB_PASSWORD=n8n_password
DB_PORT=5432

# Redis
REDIS_PORT=6379

# N8N
N8N_HOST=localhost
N8N_PORT=5678
N8N_PROTOCOL=http
WEBHOOK_URL=http://localhost:5678

# Other
TIMEZONE=UTC
LOG_LEVEL=info
EXECUTIONS_TIMEOUT=3600
```

## Common Commands

### Start Services
```bash
docker-compose up -d
```

### Stop Services
```bash
docker-compose down
```

### Stop and Remove Data
```bash
docker-compose down -v
```

### View Logs
```bash
docker-compose logs -f n8n
docker-compose logs -f postgres
docker-compose logs -f redis
```

### Check Service Status
```bash
docker-compose ps
```

### Restart a Service
```bash
docker-compose restart n8n
```

### Connect to PostgreSQL
```bash
docker exec -it n8n_postgres psql -U n8n -d n8n
```

### Connect to Redis
```bash
docker exec -it n8n_redis redis-cli
```

## First Time Setup

1. **Start the environment**:
   ```bash
   ./start.sh  # or start.bat on Windows
   ```

2. **Wait for services to be healthy** (about 30-60 seconds)

3. **Access n8n**:
   - Open http://localhost:5678 in your browser
   - Create your admin user account
   - Start building workflows!

4. **Database Connection** (if needed):
   - Host: localhost
   - Port: 5432
   - Database: n8n
   - User: n8n
   - Password: n8n_password

## Directory Purposes

### `/workflows`
Store exported n8n workflow files (.json) for version control and backup.

### `/credentials`
Contains encrypted credential files used by n8n workflows.

### `/logs`
Application logs and debug information.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| N8N_HOST | localhost | N8N hostname |
| N8N_PORT | 5678 | N8N web port |
| DB_NAME | n8n | PostgreSQL database name |
| DB_USER | n8n | PostgreSQL user |
| DB_PASSWORD | n8n_password | PostgreSQL password |
| TIMEZONE | UTC | Application timezone |
| LOG_LEVEL | info | Logging level (debug, info, warn, error) |
| EXECUTIONS_TIMEOUT | 3600 | Max execution time in seconds |
| SECURE_COOKIE | false | Use secure cookies (true for HTTPS) |

## Troubleshooting

### Containers won't start
```bash
docker-compose logs
docker system prune
docker-compose up -d
```

### Port already in use
Change ports in `.env`:
```env
N8N_PORT=5679
DB_PORT=5433
REDIS_PORT=6380
```

### Database connection errors
Ensure PostgreSQL container is healthy:
```bash
docker-compose ps
docker-compose logs postgres
```

### Out of disk space
Clean up Docker:
```bash
docker system prune -a
```

## Development Tips

### Access n8n container shell
```bash
docker exec -it n8n_main sh
```

### Restart n8n with fresh start
```bash
docker-compose restart n8n
```

### View detailed logs
```bash
docker-compose logs -f --tail=100 n8n
```

### Export workflows
Workflows are automatically saved. Export from n8n UI: Menu → Export → Download JSON

### Backup data
```bash
docker-compose exec postgres pg_dump -U n8n n8n > backup.sql
```

### Restore from backup
```bash
cat backup.sql | docker-compose exec -T postgres psql -U n8n n8n
```

## Performance Optimization

For better performance:

1. **Increase Docker memory** in Docker Desktop settings (4GB+ recommended)
2. **Adjust EXECUTIONS_TIMEOUT** based on workflow complexity
3. **Monitor logs** for errors and optimize workflows
4. **Use Redis** for caching expensive operations

## Security Considerations

For production deployments:

1. Change default passwords in `.env`
2. Set `SECURE_COOKIE=true` when using HTTPS
3. Configure proper SMTP for email notifications
4. Use environment-specific `.env` files
5. Enable authentication on Redis
6. Use firewall rules to restrict access

## Additional Resources

- [n8n Documentation](https://docs.n8n.io/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/documentation)

## Support

For issues with this setup, check:
1. Docker is running: `docker info`
2. Required ports are available
3. `.env` file is correctly configured
4. Logs for error messages: `docker-compose logs`

---

**Created**: January 2026
**Last Updated**: January 13, 2026
