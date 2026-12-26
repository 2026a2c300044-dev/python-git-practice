# Smart Ride Fare Advisor
Week 3 · Lesson 2 | Python 3.9+ | Offline exercise

Enter a positive distance in km, traffic level and ride type, in that order.
Basic fare = base + distance × rate. Estimated fare = basic fare × traffic factor.

| Ride | Base INR | INR/km |
|---|---:|---:|
| Economy | 50 | 12 |
| Comfort (practice) | 75 | 15 |
| Premium (practice) | 100 | 20 |

Low ×1.0, medium ×1.2, high ×1.5. Keep these rates unchanged.
See data/trips.csv for expected results. No credentials or external services are needed.

## Run from the extracted project root
```sh
cd src
python -m ride_advisor.main
python -m unittest discover -s ../tests -v
```
Use python3 if required. The tests run from src so Python can locate the package.
The optional .env.example shows a blank placeholder for future use. No key is used.
