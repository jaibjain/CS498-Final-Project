# CS498-Final-Project

## MongoDB Setup
1. Create a new project and deploy a cluster on MongoDB Atlas. Our implementation uses an M20 cluster, which is recommended for comparable query performance.
2. Configure a database user with read and write permissions for the project database.
3. Authorize your current IP address.
4. Obtain the cluster's connection string and connect to the cluster in MongoDB Compass.
5. Create a database named eurovision.
6. Create a collection named tweets.

## Repository Setup
1. Clone the GitHub repository
2. Install the required Python dependencies
```
pip3 install -r requirements.txt
```

## Connection Configuration
Create an .env file in the root directory of your repository and add your MongoDB URI string, database name, and collections name as follows:

```
MONGO_URI = mongodb+srv://<db_username>:<db_password>@<cluster_address>/
MONGO_DB = eurovision
MONGO_COLLECTION = tweets
```

Replace the placeholders in with your database credentials and cluster address.

## Data Cleaning and Loading
1. Download all of the json files from [Twitter Dataset](https://www.kaggle.com/datasets/patrickjoan/twitter-data-from-2018-eurovision-final) and add to the root directory of your repository.
2. Run the preprocessing script convert.py from the root directory.
```
python3 convert.py
```
3. Open MongoDB Compass and connect to your cluster.
4. Import all converted JSON files into the tweets collection using **Add Data** &rarr; **Import JSON or CSV files**.

## Indexes
1. On MongoDB Compass, select the `tweets` collection and click the **Indexes** tab
2. Select **Create Index**, and create individual indexes for the following fields with `1 (asc)` as the index type:
    - `user.id`
    - `in_reply_to_status_id`
    - `user.screen_name`
    - `retweeted_status.place.country`
    - `in_reply_to_status_id_str`
    - `place.country`
3. Click **Create Index** and wait until all indexes are marked as **Ready**.

## Starting the Frontend
1. From the root directory of the repository, run app.py.
```
python3 app.py
```
2. Open a web browser and navigate to http://127.0.0.1:5050/.

## Running Queries
All six implemented queries can be executed through the frontend. Select the desired query from the sidebar, provide input parameters if needed, and click run query to display results. 
