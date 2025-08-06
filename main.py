import requests
from dotenv import load_dotenv
from newsapi import NewsApiClient
import os
from twilio.rest import Client

load_dotenv()
STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
FUNCTION="TIME_SERIES_DAILY"
parameters={
    "symbol":STOCK,
    "function":FUNCTION,
    "apikey":os.getenv("ALP_API"),
}
## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
response = requests.get(url="https://www.alphavantage.co/query",params=parameters)
data=response.json()
date=data["Time Series (Daily)"]
date_list=[value for (key,value) in date.items()]
day_before_yesterday=date_list[1]
yesterday=date_list[0]
day_before_yesterday_stock=float(day_before_yesterday["4. close"])
yesterday_stock=float(yesterday["4. close"])
print(day_before_yesterday_stock,yesterday_stock)
price_diff=abs(yesterday_stock-day_before_yesterday_stock)
percent_change=(price_diff/day_before_yesterday_stock)*100
if price_diff >= 0:
    print("News")


## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.
newsapi = NewsApiClient(api_key=os.getenv("NEWS_API"))

# /v2/top-headlines
top_headlines = newsapi.get_top_headlines(q='bitcoin',
                                          sources='bbc-news,the-verge',
                                          category='business',
                                          language='en',
                                          country='us')

# /v2/everything
all_articles = newsapi.get_everything(q='bitcoin',
                                      sources='bbc-news,the-verge',
                                      domains='bbc.co.uk,techcrunch.com',
                                      from_param='2017-12-01',
                                      to='2017-12-12',
                                      language='en',
                                      sort_by='relevancy',
                                      page=2)

# /v2/top-headlines/sources
sources = newsapi.get_sources()
print(sources)

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number.
account_sid=os.getenv("ACCOUNT_SID")
auth_token=os.getenv("AUTH_TOKEN")
client = Client(account_sid,auth_token)
message = client.messages.create(
    to="whatsapp:+2349137768526",
    from_="whatsapp:+14155238886",
    body=sources,
)

#Optional: Format the SMS message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

