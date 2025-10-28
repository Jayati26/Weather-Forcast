import requests
from twilio.rest import Client

account_sid= "ACed8df8249327fa3943a1a739e195489a"
auth_token="d73aaab335cc6f385ac0d3910d267243"
parameters = {
    "lat" :33.565109,
    "lon" :73.016914,
    "appid":"e0524070ab076535bc3fdd337bfbf538",
    "cnt" : 4
}
client = Client(account_sid,auth_token)
response= requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
#api_key= "e0524070ab076535bc3fdd337bfbf538"
response.raise_for_status()
weather_data= response.json()
#print(weather_data["list"][0]["weather"][0]["id"])
# print(response.status_code)

will_rain=False


for hour_data in weather_data["list"]:
    condition_code=hour_data["weather"][0]["id"]
    if int(condition_code)<700:
        will_rain=True
if will_rain:
    message= Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Remember to bring an ☔",
        from_="+15206360398",
        to="+9145891 35819",
    )
    # message = client.messages.create(
    #     from_="whatsapp:+14155238886",
    #     body="It's going to rain today. Remember to bring an ☔- Jayati",
    #     to="whatsapp:+910002335723",
    # )
    print(message.status)

