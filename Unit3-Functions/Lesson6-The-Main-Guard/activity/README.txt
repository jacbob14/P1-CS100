CALCULATOR | INDEPENDENT ACTIVITY
Extract into a new folder, separate from the sandbox.
1. Finish the total in checkout.py. Run it and trip_budget.py. Identify which lines are tests and which are actual results.
2. Add the main guard to calculator.py. Compare running it directly with running each caller. The test prints should appear only when running the helper directly.
3. Write per_person(total, people) in calculator.py outside the guard. Call it from both files to print the equal shares, without duplicating the division. All headcounts are positive.
4. Put a test print for per_person(36, 3) inside the guard. Verify that it prints on a direct run but not when imported.
Done early: Check a non-even split, such as 10 for 4 people. Predict before running.
