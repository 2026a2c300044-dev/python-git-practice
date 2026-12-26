# Smart Ride Fare Advisor | Self-paced lab
No grade, submission or real API key. Open RideLab in VS Code. Use Python 3.9+ (python3 or py -3 if needed). Work only in project/. Keep compare/ and check.py outside your Git repository.

## 1. Diagnose
Run python project/main.py in the RideLab terminal. The missing utils package is intentional. Find both functions in ride.py. Predict the cost of a 15 km Economy ride in high traffic: (50 + 15 × 12) × 1.5 = INR 345.
Run python check.py for a baseline. TRY means a next step. The checker pauses at the first item to fix.

## 2. Repair
Move main.py into project/src/ride_advisor/ and ride.py into its utils/ subfolder. Add empty __init__.py files to both package folders. Move trips.csv to project/data/ and test_ride.py to project/tests/. Update both imports. Keep the original inputs, outputs and test cases so the checker recognises them.
Remove the unused pretend API key. At the project root add .env.example with API_KEY= (blank), requirements.txt with a comment that only the standard library is needed, and .gitignore with these separate lines:
```
.env
.venv/
__pycache__/
*.pyc
```
No .env file is necessary.

## 3. Verify
In a second terminal, from RideLab/project/src run:
```
python -m ride_advisor.main
python -m unittest discover -s ../tests -v
```
Add those commands and the starting folder to project/README.md. In the first terminal run python check.py again. It checks the expected layout, selected configuration strings, commands, output and tests. It is not a secret scanner and does not check GitHub.
If stuck, see HINTS.md. Compare one file at a time with compare/ after attempting the repair. If you need to restart, extract the ZIP to a new folder.

## 4. Practise publishing
Create an empty private repository named ride-advisor on GitHub. Leave the README and other initialisation options off. In the first terminal run:
```
cd project
git init
git branch -M main
git add src tests data README.md .gitignore .env.example requirements.txt
git status
git diff --cached
```
Confirm only the intended files are staged. Check the blank template and inspect for private values. Then run:
```
git commit -m "Organise ride advisor and fix package imports"
git remote add origin https://github.com/YOUR-USERNAME/ride-advisor.git
git push -u origin main
```
Replace the example URL with your repository URL. Refresh GitHub and look for the latest commit, src/ and tests/. No link needs to be shared. If offline, keep your local commit and finish the push when connected.
