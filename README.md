# Mzigo Logistics ZM 🚚
**No Truck Returns Empty.**

Mzigo is a Zambia-focused freight marketplace connecting traders who need cargo moved with fleet owners who have available truck capacity.

## Current product features
- Trader and fleet-owner accounts, with separate sign-up and sign-in pages.
- Fleet owners can publish available truck capacity.
- Traders can request bookings and view booking history.
- Zambia administrative place search covering provinces, districts, constituencies and wards.
- Opt-in GPS sharing for a booked journey, with a live map and road-route ETA estimate when a mapped destination is available.
- Rules-based corridor price estimates (not machine-learning AI).

## Live service
- Website/API: https://mzigo-bot.onrender.com
- Health check: https://mzigo-bot.onrender.com/api/health
- API docs: https://mzigo-bot.onrender.com/docs

## Zambia location data
The included `zambia_places.json` contains 2,135 administrative place records: 10 provinces, 116 districts, 156 constituencies and 1,853 wards. Source: Open Admin Data — https://github.com/open-admin-data/zambia-administrative-divisions — CC BY 4.0. Attribution is included in the data file.

**Coverage note:** this administrative gazetteer is not yet a complete gazetteer of every named village, township, farm or informal settlement. Those settlement layers need to be added and validated separately.

## Live tracking notes
GPS sharing is opt-in and requires the fleet owner to open a booking's tracking page and grant browser location permission. The map refreshes from submitted device coordinates. Road distance and ETA are estimates from the OSRM routing service and may be unavailable where the destination has no mapped coordinate. Mzigo does not claim to provide guaranteed arrival times.

## How it works
1. A fleet owner publishes a truck and available capacity.
2. A trader requests a booking for the required cargo weight.
3. The fleet owner can share GPS for that booking.
4. The trader can view the latest shared location and an estimated road route.

## Deployment
The app is served by FastAPI. Render must deploy the latest `main` branch commit before new pages and APIs appear on the public website. Configure a persistent PostgreSQL database and production `SECRET_KEY` in Render for production use.
