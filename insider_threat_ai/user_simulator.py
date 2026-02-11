import pandas as pd

# Create fake user activity data
data = {
    "login_time": [8, 9, 10, 2, 3, 11, 1],
    "files_accessed": [5, 6, 4, 20, 25, 3, 30],
    "is_threat": [0, 0, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

# Save data to CSV file
df.to_csv("user_data.csv", index=False)

print("User data created successfully!")
