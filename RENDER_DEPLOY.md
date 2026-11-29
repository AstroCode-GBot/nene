# KNIGHT-GLORY — Render FREE deployment

## Free deployment setup
This Blueprint uses Render's Free Web Service plan. No paid persistent disk is configured.

## Deploy
1. Upload the extracted project to a **private** GitHub repository.
2. In Render, choose **New + → Blueprint** and connect that repository.
3. Review and create the service.
4. Set a strong `ADMIN_PASSWORD` environment variable in Render.
5. Wait for the build and open the service URL.

## Important limitations of Render Free
- The service may spin down after a period without inbound traffic and needs time to wake up.
- The local filesystem is ephemeral. JSON data, tokens, and team files stored by this app may be lost after a restart, redeploy, or instance replacement.
- `/tmp/knight-glory-data` is temporary storage, not a persistent disk.
- Background bot tasks cannot be relied on to run continuously while a free web service is sleeping.
- This application uses long-running background tasks and game-network connections. Therefore the website may load on Free, but continuous bot automation and durable account/team data cannot be guaranteed.
- Render's free-plan limits and availability can change; check the current Render dashboard.

## Data and security
- Original application source, templates, assets, APIs, and JSON files were retained.
- Keep the GitHub repository private. The original archive includes account credentials and tokens.
- Set a new strong admin password in Render; rotate credentials/tokens that may have been exposed.
