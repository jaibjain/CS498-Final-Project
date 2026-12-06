# CS498-Final-Project

## MongoDB Setup
1. Create an account on MongoDB Atlas.
2. Create a new project.
3. Deploy a cluster with enough storage capacity for the dataset. Any supported region and provider can be selected although it is recommended to select a nearby region. Our implementation uses an M20 cluster, which is recommended for comparable query performance.
4. Under **Database & Network Access**, verify that a database user exists. If not, create one with read and write permissions for the project database.
5. Under **IP Access List**, verify that your current IP address is authorized. If not, select **Add IP Address** and add your current address.
6. Navigate back to the cluster and select **Connect**.
7. For the connection method, select **Compass**.
8. Install MongoDB Compass for data loading if not already installed.
9. Save the connection string.
10. Open MongoDB Compass and select Add new connection.
11. Paste the connection string from earlier and paste it in the URI box. Replace <db_password> with the password for your database user.
12. Click **Save & Connect**.
13. Create a database named eurovision.
14. Create a collection named tweets.

## Repository Setup
1. Clone the GitHub repository and navigate to the project directory
2. Install the required Python dependencies in requirements.txt

## Connection Configuration
Create an .env file in the root directory of your repository and add your MongoDB URI string, database name, and collections name as follows:

```
MONGO_URI = mongodb+srv://<db_username>:<db_password>@<cluster_address>/
MONGO_DB = eurovision
MONGO_COLLECTION = tweets
```

Replace the placeholders in with your database credentials and cluster address.

## Data Cleaning and Loading
1. Download all of the json files from https://www.kaggle.com/datasets/patrickjoan/twitter-data-from-2018-eurovision-final and add to the root directory of your repository.
2. Run the preprocessing script convert.py from the root directory.
3. Open MongoDB and connect to your cluster.
4. Navigate to the tweets collection within the eurovision database.
5. Select **Add Data**, then select **Import JSON or CSV file**.
6. Select a converted JSON file.
7. Select **Import**.
8. Repeat steps 5-7 for all of the remaining JSON files.


