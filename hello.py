#!/usr/bin/env python3

from dotenv import load_dotenv
import os
load_dotenv()

id = os.getenv("WCL_CLIENT_ID")
secret = os.getenv("WCL_CLIENT_SECRET")
print(id)
print(secret)
