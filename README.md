# QA Analyst Technical Assessment

**Candidate:** Derrick Lor
**Language Used:** Python
**Completion Date:** 10/21/25

## Part 1: Functional Programming
- **Time Spent:** ~10 minutes
- **Approach:** Make a single pass through the list whilst building a result list. If the element is not in the result list, add it, else it's a duplicate and ignore it. This approach preserves the order of the original list and excludes any duplicates.

## Part 2: API Testing  
- **Time Spent:** ~15 minutes
- **Approach:** Using the requests and unittest python modules. Use the requests.get and requests.post methods to fetch and receive responses. Then use the unittest.assertEquals to test for equality and unittest.assertIn to test if subfields exists. 

## How to Run
### Part 1
[Instructions to run functional programming solution]
> cd qa-analyst-assessment/part1-functional

> python solution.py

### Part 2
[Instructions to run API tests]
> pip install requests

> cd qa-analyst-assessment/part2-api-testing

> python solution.py