#!/usr/bin/env python3

from dotenv import load_dotenv
import os
import requests
load_dotenv()

id = os.getenv("WCL_CLIENT_ID")
secret = os.getenv("WCL_CLIENT_SECRET")


def getToken():
    if id and secret:
        response = requests.post("https://www.warcraftlogs.com/oauth/token",
                                 auth=(id, secret), data={"grant_type": "client_credentials"})
        return response.json()


# def getReports(args):
#     response = requests.post()

print(getToken())
