
# Throughput Forecasting model

A web app to automate timeseries analysis 



# running locally 

create virtual environment before running the code

```
cd ./user_experience_ts
pip install -r requirements.txt
streamlit run streamlit_app.py

```


# running the docker container 

```
docker build -t "streamlit_app:v1" .
sudo docker run "streamlit_app:v1"

```


